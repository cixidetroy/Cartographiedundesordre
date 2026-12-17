"""Convertit une page HTML du Digest (page du jour ou archive) en note Markdown, au format des numéros
du vault (Le Digest/AAAA-MM-JJ.md). Sont laissés de côté : l'agrég du jour, l'entretien du jour
(privés) et le bloc de suivi en commentaire.
Usage : python3 -I digest_html2md.py page.html sortie_dossier  → écrit sortie_dossier/AAAA-MM-JJ.md"""
import pathlib
import re
import sys

from bs4 import BeautifulSoup, Comment, NavigableString, Tag

MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août",
        "septembre", "octobre", "novembre", "décembre"]
TITRES = {
    "actu": "📰 Actualité", "science": "🔭 Sciences", "quotidien": "🧲 Physique du quotidien",
    "tech": "💾 Tech & IA", "histoire": "🏛️ Histoire, ce jour-là",
    "france": "🇫🇷 Histoire de France — feuilleton", "bresil": "🇧🇷 Histoire du Brésil — feuilleton",
    "culture": "🎻 Culture générale", "plateau": "🎲 Jeu de société — analyse",
    "jv": "🕹️ Jeu vidéo — actu", "litt": "🚀 Littérature (SF et imaginaire)",
}
ORDRE = ["actu", "science", "quotidien", "tech", "histoire", "france", "bresil", "culture",
         "plateau", "jv", "litt"]
PRIVE = {"agreg", "entretien"}
CALLOUTS = {"prudence": "warning", "angle game design": "tip", "à tester": "example",
            "côté cours": "info", "à retenir": "info"}
# rubrique d'accueil des encadrés « Si tu as le temps », selon le libellé
BONUS = [("actualit", "actu", "Pour aller plus loin…"), ("ce jour-là", "histoire", "En plus, ce jour-là…"),
         ("science", "science", "Pour aller plus loin…"), ("tech", "tech", "Pour aller plus loin…"),
         ("culture", "culture", "Pour aller plus loin…"), ("jeu vid", "jv", "Pour aller plus loin…"),
         ("jeu", "plateau", "Pour aller plus loin…"), ("littérature", "litt", "Pour aller plus loin…")]


def inline(el):
    out = []
    for c in el.children:
        if isinstance(c, Comment):
            continue
        if isinstance(c, NavigableString):
            out.append(str(c))
            continue
        n = c.name
        t = inline(c)
        if n in ("b", "strong"):
            out.append(f"**{t.strip()}**" + (" " if t.endswith(" ") else ""))
        elif n in ("i", "em"):
            out.append(f"*{t.strip()}*" + (" " if t.endswith(" ") else ""))
        elif n in ("sub", "sup"):
            out.append(f"<{n}>{t}</{n}>")
        elif n == "br":
            out.append("<br>")
        elif n == "a" and c.get("href", "").startswith("http"):
            out.append(f"[{t}]({c['href']})")
        else:
            out.append(t)
    s = "".join(out)
    return re.sub(r"[ \t\n]+", " ", s).replace("’", "'").strip()


def callout(texte):
    m = re.match(r"^([^:]{2,40}?) ?: (.*)$", texte, re.S)
    if m and m.group(1).lower() in CALLOUTS:
        return f"> [!{CALLOUTS[m.group(1).lower()]}] {m.group(1)}\n> {m.group(2)}"
    if m:
        return f"> [!note] {m.group(1)}\n> {m.group(2)}"
    return f"> [!note]\n> {texte}"


def corps(conteneur):
    """Paragraphes, encadrés et sources d'un article."""
    blocs = []
    for el in conteneur.children:
        if not isinstance(el, Tag):
            continue
        cl = el.get("class") or []
        if "entry-head" in cl or el.name == "summary" or "episode" in cl or "chapter-label" in cl:
            continue
        if el.name == "p":
            t = inline(el)
            if not t:
                continue
            blocs.append(f"*{t}*" if ("next" in cl or "lede" in cl) else t)
        elif "aside" in cl or "facts" in cl or "verdict" in cl:
            t = inline(el)
            blocs.append(f"> [!success] Verdict\n> {t}" if "verdict" in cl else callout(t))
        elif "source" in cl:
            t = inline(el)
            t = re.sub(r"^Sources? ?: ?", "", t)
            blocs.append(f"**Sources :** {t}")
        elif el.name == "ul" and "timeline" in cl:
            items = []
            for li in el.find_all("li", recursive=False):
                yr = li.find(class_="yr")
                y = inline(yr) if yr else ""
                if yr:
                    yr.extract()
                items.append(f"**{y}** : {inline(li)}" if y else inline(li))
            blocs.append("> [!abstract] Frise\n> " + " · ".join(items))
        elif el.name in ("ul", "ol"):
            blocs.append("\n".join(f"- {inline(li)}" for li in el.find_all("li", recursive=False)))
        elif el.name == "h3":
            blocs.append(f"#### {inline(el)}")
        elif "chapter" in cl:
            lab = el.find(class_="chapter-label")
            num = inline(lab.find(class_="num")) if lab and lab.find(class_="num") else ""
            h3 = inline(lab.find("h3")) if lab and lab.find("h3") else ""
            blocs.append(f"### {num} {h3}".replace("  ", " "))
            blocs.append(corps(el))
        elif el.name == "div" and ("bonus-body" in cl or not cl):
            blocs.append(corps(el))
        elif el.name in ("figure", "img"):
            continue
        else:
            t = inline(el)
            if t:
                blocs.append(t)
    return "\n\n".join(b for b in blocs if b)


def rubrique(el):
    p = el.find("p", class_="rubric")
    if not p:
        return None, ""
    cls = [c for c in p.get("class", []) if c != "rubric"]
    return (cls[0] if cls else None), inline(p)


def convertir(html):
    soup = BeautifulSoup(html, "html.parser")
    for c in soup.find_all(string=lambda s: isinstance(s, Comment)):
        c.extract()
    for t in soup.find_all(["svg", "script", "style"]):
        t.decompose()
    date_txt = inline(soup.find(class_="masthead").find(class_="date"))
    m = re.search(r"(\w+) (\d{1,2})(?:er)? (\w+) (\d{4})", date_txt)
    jour_sem, j, mois, an = m.group(1), int(m.group(2)), m.group(3), int(m.group(4))
    date = f"{an}-{MOIS.index(mois.lower()) + 1:02d}-{j:02d}"

    articles = {k: [] for k in ORDRE}
    autres, dossier = [], None
    for el in soup.find_all(["section", "details"]):
        cl = el.get("class") or []
        if "rubric" in cl:  # entretien
            continue
        r, lib = rubrique(el)
        if r in PRIVE or r is None:
            continue
        h2 = el.find("h2")
        titre = inline(h2) if h2 else lib
        if r == "dossier":
            dossier = (titre, corps(el))
            continue
        if r == "bonus":
            dest, pref = None, "Pour aller plus loin…"
            for k, d, p in BONUS:
                if k in lib.lower():
                    dest, pref = d, p
                    break
            dest = dest or "actu"
            articles[dest].append((f"{pref} {titre}", corps(el.find(class_="bonus-body") or el)))
            continue
        ep = el.find(class_="episode")
        if ep:
            e = inline(ep)
            m2 = re.match(r"^([^:]{1,30}) : (.*)$", titre)
            if m2 and m2.group(1) in e:
                titre = m2.group(2)
            titre = f"{e} : {titre}"
        if r == "actu" and lib.lower().startswith("ailleurs"):
            titre = f"Ailleurs… {titre}"
        if r in articles:
            articles[r].append((titre, corps(el)))
        else:
            autres.append((lib, titre, corps(el)))

    L = ["---", f'titre: "Le Digest — {jour_sem.capitalize()} {j} {mois} {an}"', f"date: {date}",
         "type: digest", "tags:", "  - digest", "---", "", f"# Le Digest — {jour_sem.capitalize()} {j} {mois} {an}", ""]
    for k in ORDRE:
        if not articles[k]:
            continue
        L += ["", f"## {TITRES[k]}", ""]
        for t, b in articles[k]:
            L += [f"### {t}", "", b, ""]
        L.append("---")
    for lib, t, b in autres:
        L += ["", f"## {lib}", "", f"### {t}", "", b, "", "---"]
    if dossier:
        L += ["", f"## 📜 Le dossier — {dossier[0]}", "", dossier[1], "", "---"]
    L += ["", f"*Le Digest — numéro du {jour_sem.lower()} {j} {mois} {an}.*", ""]
    return date, "\n".join(L)


if __name__ == "__main__":
    date, md = convertir(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
    out = pathlib.Path(sys.argv[2]) / f"{date}.md"
    out.write_text(md, encoding="utf-8")
    print(out)
