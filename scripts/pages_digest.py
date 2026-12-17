"""Construit les pages qui dépendent des articles du Digest.

Usage : python3 -I scripts/pages_digest.py   (depuis la racine du site)

Pages produites (toutes regénérées à chaque appel, ne pas les modifier à la main) :
- content/Le Digest/index.md          : la page du Digest
- content/Le Digest/Ephemeride.md     : « Ça s'est passé… », par jour de l'année
- content/Feuilletons/*.md            : les deux feuilletons, épisodes dans l'ordre
- content/Experiences/index.md        : toutes les expériences « À tester »
- content/tags/digest/*.md            : titres des pages de rubrique
- dans content/index.md, le bloc entre <!-- auto:accueil --> et <!-- /auto:accueil -->
- dans chaque épisode de feuilleton, les liens « précédent / suivant »
"""
import datetime
import html
import json
import pathlib
import re
import subprocess
import urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
DIGEST = CONTENT / "Le Digest"
ARTICLES = DIGEST / "Articles"

MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août",
        "septembre", "octobre", "novembre", "décembre"]
MOIS_COURT = ["janv.", "févr.", "mars", "avril", "mai", "juin", "juil.", "août",
              "sept.", "oct.", "nov.", "déc."]
JOURS = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"]

# tag -> (libellé de la rubrique, libellé court dans la liste du dernier numéro)
RUBRIQUES = [
    ("actualite", "Actualité", "Actualité"),
    ("sciences", "Sciences", "Sciences"),
    ("physique", "Physique du quotidien", "Physique"),
    ("tech-ia", "Tech & IA", "Tech & IA"),
    ("ca-s-est-passe", "Ça s'est passé…", "Ça s'est passé"),
    ("feuilleton-france", "Feuilleton : Histoire de France", "Feuilleton France"),
    ("feuilleton-bresil", "Feuilleton : Histoire du Brésil", "Feuilleton Brésil"),
    ("culture", "Culture", "Culture"),
    ("jeux-societe", "Jeux de société", "Jeu de société"),
    ("jeux-video", "Jeux vidéo", "Jeu vidéo"),
    ("sf", "Science-fiction", "SF"),
    ("dossier", "Dossiers", "Dossier"),
]
ORDRE = {t: i for i, (t, _, _) in enumerate(RUBRIQUES)}
COURT = {t: c for t, _, c in RUBRIQUES}
LONG = {t: l for t, l, _ in RUBRIQUES}

FEUILLETONS = [
    ("feuilleton-france", "Histoire de France",
     "Toute l'histoire de France, racontée dans l'ordre, un épisode par numéro du Digest.",
     "Les épisodes 1 à 43 sont parus avant que les numéros du Digest ne soient conservés : ils ne sont pas sur le site."),
    ("feuilleton-bresil", "Histoire du Brésil",
     "L'histoire du Brésil, des premiers peuples à aujourd'hui, un épisode par numéro du Digest.",
     "Les épisodes 1 à 3 sont parus avant que les numéros du Digest ne soient conservés : ils ne sont pas sur le site."),
]

DOMAINES = ["Lumière", "Ciel & espace", "Chaleur & froid", "Mouvement & forces",
            "Eau & glace", "Chimie", "Ondes & sons", "Autres"]

AUTO = "<!-- Page construite par scripts/pages_digest.py : ne pas la modifier à la main. -->\n"


# ---------- lecture ----------

def lire(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    fm, body = (m.group(1), text[m.end():]) if m else ("", text)
    meta = {"tags": re.findall(r"^  - digest/(\S+)", fm, re.M)}
    for k in ("title", "date", "jour", "annee", "episode"):
        mm = re.search(rf"^{k}: (.*)$", fm, re.M)
        if mm:
            meta[k] = mm.group(1).strip().strip('"')
    meta["body"] = body
    meta["path"] = path
    return meta


def slugs(paths):
    rel = [str(p.relative_to(CONTENT)) for p in paths]
    out = subprocess.run(["node", str(ROOT / "scripts" / "slugs.mjs")], input="\n".join(rel),
                         capture_output=True, text=True, check=True).stdout
    table = json.loads(out)
    res = {}
    for p, r in zip(paths, rel):
        s = table[r]
        s = s[:-len("index")] if s.endswith("/index") or s == "index" else s
        res[p] = "/" + urllib.parse.quote(s, safe="/'(),!*-._~«»")
    return res


def e(s):
    return html.escape(s, quote=True)


def date_longue(iso):
    d = datetime.date.fromisoformat(iso)
    jour = "1er" if d.day == 1 else str(d.day)
    return f"{JOURS[d.weekday()].capitalize()} {jour} {MOIS[d.month - 1]} {d.year}"


def date_courte(iso):
    d = datetime.date.fromisoformat(iso)
    jour = "1er" if d.day == 1 else str(d.day)
    return f"{jour} {MOIS_COURT[d.month - 1]} {d.year}"


def jour_lisible(mmjj):
    m, j = (int(x) for x in mmjj.split("-"))
    return f"{'1er' if j == 1 else j} {MOIS[m - 1]}"


def annee_lisible(a):
    if not a:
        return ""
    return f"{a[1:]} av. J.-C." if a.startswith("-") else a


def titre_court(t):
    t = re.sub(r"^(Ailleurs…|Pour aller plus loin…|En plus, ce jour-là…)\s*", "", t)
    return t


def sans_date(t):
    """« 10 décembre 1948 : la Déclaration… » -> « la Déclaration… »"""
    t = titre_court(t)
    t = re.sub(r"^(\d{1,2}(er)? \w+ -?\d{1,4}( (avant notre ère|av\. J\.-C\.))? ?: )", "", t)
    m = re.match(r"^Née? un \d{1,2}(er)? \w+ : ", t)
    if m:
        reste = t[m.end():]
        t = ("Naissance d'" if reste[:1].lower() in "aeiouyhéèêâîô" else "Naissance de ") + reste
    return t[:1].upper() + t[1:]


def a_tester(body):
    """Texte de l'expérience : encadré « À tester » (anciens numéros) ou « Pour l'oral » (depuis le 11/12/2026)."""
    m = re.search(r"> \[!example\][^\n]*\n((?:>[^\n]*\n?)+)", body)
    if m:
        txt = " ".join(l.lstrip("> ").strip() for l in m.group(1).splitlines())
    else:
        m = re.search(r"\*\*Pour l'oral :\*\*\s*(.+)", body)
        if not m:
            return ""
        txt = m.group(1)
        x = re.search(r"Expérience\s*:\s*(.+)", txt)
        txt = x.group(1) if x else re.sub(r"^accroche\s*:\s*«[^»]*»\s*", "", txt)
    txt = re.sub(r"\*\*|\*|\[\[|\]\]", "", txt).strip()
    return txt[:1].upper() + txt[1:]


def cote_cours(body):
    m = re.search(r"> \[!info\] Côté cours\n> ([^\n]+)", body)
    if not m:
        return ""
    return re.split(r"\. Parties|, Cours |\. Cours ", m.group(1))[0].strip().rstrip(".")


DOM_COURS = [("Chim.", "Chimie"), ("ptique", "Lumière"), ("umière", "Lumière"), ("onde", "Ondes & sons"),
             ("Onde", "Ondes & sons"), ("sinusoïdal", "Ondes & sons"), ("ésonance", "Ondes & sons"),
             ("coustique", "Ondes & sons"), ("hermo", "Chaleur & froid"), ("iffusion", "Chaleur & froid"),
             ("écanique", "Mouvement & forces"), ("inématique", "Mouvement & forces"),
             ("ynamique", "Mouvement & forces"), ("luide", "Mouvement & forces"), ("ravitation", "Ciel & espace")]


def domaine_de(cours):
    for k, d in DOM_COURS:
        if k in cours:
            return d
    return "Autres"


# ---------- articles ----------

def charger():
    arts = [lire(p) for p in sorted(ARTICLES.glob("*.md"))]
    numeros = sorted(p for p in DIGEST.glob("2026-*.md"))
    url = slugs([a["path"] for a in arts] + numeros + [
        CONTENT / "Feuilletons/index.md", CONTENT / "Experiences/index.md",
        DIGEST / "Ephemeride.md", DIGEST / "index.md",
        CONTENT / "Feuilletons/Histoire de France.md", CONTENT / "Feuilletons/Histoire du Brésil.md"])
    for a in arts:
        a["url"] = url[a["path"]]
    return arts, numeros, url


def rang(a):
    t = a["title"]
    extra = 1 if re.match(r"(Ailleurs|Pour aller plus loin|En plus, ce jour-là)", t) else 0
    if t.startswith("Pour aller plus loin"):
        extra = 2
    return (ORDRE.get(a["tags"][0], 99), extra)


# ---------- feuilletons ----------

def feuilletons(arts, url):
    out = {}
    for tag, nom, intro, manque in FEUILLETONS:
        eps = sorted((a for a in arts if tag in a["tags"] and "episode" in a),
                     key=lambda a: int(a["episode"]))
        out[tag] = eps
        # liens précédent / suivant dans chaque épisode
        for i, a in enumerate(eps):
            body = re.sub(r"\n*<nav class=\"cdd-prevnext\">.*?</nav>\n*", "\n", a["body"], flags=re.S).rstrip()
            prev = eps[i - 1] if i > 0 else None
            nxt = eps[i + 1] if i + 1 < len(eps) else None
            gauche = (f'<a href="{prev["url"]}"><small>← Épisode {prev["episode"]}</small>'
                      f'{e(sans_titre_ep(prev["title"]))}</a>') if prev else "<span></span>"
            droite = (f'<a class="droite" href="{nxt["url"]}"><small>Épisode {nxt["episode"]} →</small>'
                      f'{e(sans_titre_ep(nxt["title"]))}</a>') if nxt else \
                     f'<a class="droite" href="{url[CONTENT / ("Feuilletons/" + nom + ".md")]}"><small>Tous les épisodes</small>{e(nom)}</a>'
            nav = f'\n\n<nav class="cdd-prevnext">{gauche}{droite}</nav>\n'
            text = a["path"].read_text(encoding="utf-8")
            head = text[: len(text) - len(a["body"])]
            a["path"].write_text(head + body + nav, encoding="utf-8")
        # page du feuilleton
        lignes = [f"---\ntitle: {nom}\ndescription: {intro}\n---\n", AUTO,
                  '<div class="cdd-orn cdd-orn-egypte cdd-orn-short"></div>\n',
                  f"{intro} {manque}\n", '<ol class="cdd-episodes">']
        for a in eps:
            dates, titre = decoupe_ep(a["title"])
            lignes.append(f'<li><span class="n">n° {a["episode"]}</span><span><a class="internal" href="{a["url"]}">{e(titre)}</a>'
                          f'<small>{e(dates)} · Digest du {date_courte(a["date"])}</small></span></li>')
        lignes.append("</ol>\n")
        (CONTENT / "Feuilletons" / f"{nom}.md").write_text("\n".join(lignes), encoding="utf-8")
    # page d'entrée des feuilletons
    cartes = []
    for tag, nom, intro, _ in FEUILLETONS:
        eps = out[tag]
        cartes.append(carte_feuilleton(tag, nom, eps, url))
    page = (f"---\ntitle: Les feuilletons\ndescription: Deux histoires racontées dans l'ordre, une page à la fois.\n---\n"
            + AUTO + '<div class="cdd-orn cdd-orn-egypte cdd-orn-short"></div>\n\n'
            "Chaque numéro du Digest raconte un épisode de deux grandes histoires, dans l'ordre.\n\n"
            '<div class="cdd-duo">' + "".join(cartes) + "</div>\n")
    (CONTENT / "Feuilletons" / "index.md").write_text(page, encoding="utf-8")
    return out


def sans_titre_ep(t):
    return decoupe_ep(t)[1]


def decoupe_ep(t):
    m = re.match(r"Épisode \d+ · (.*?) : (.*)$", t)
    return (m.group(1), m.group(2)[:1].upper() + m.group(2)[1:]) if m else ("", t)


def carte_feuilleton(tag, nom, eps, url):
    orn = "cdd-orn-grece" if tag == "feuilleton-france" else "cdd-orn-azteque"
    page = url[CONTENT / ("Feuilletons/" + nom + ".md")]
    if not eps:
        return f'<article class="cdd-bloc"><span class="cdd-orn {orn}"></span><h3>{e(nom)}</h3></article>'
    der = eps[-1]
    dates, titre = decoupe_ep(der["title"])
    retenir = re.search(r"\*\*À retenir :\*\*\s*(.+)", der["body"])
    retenir = retenir.group(1).strip() if retenir else ""
    retenir = retenir[:1].upper() + retenir[1:]
    return (f'<article class="cdd-bloc"><span class="cdd-orn {orn}"></span><h3>{e(nom)}</h3>'
            f'<p class="cdd-kicker">Dernier épisode · n° {der["episode"]} · {e(dates)}</p>'
            f'<p class="cdd-gros">{e(titre)}</p><p>{e(retenir)}</p>'
            f'<p class="cdd-liens"><a class="internal" href="{der["url"]}">Lire l\'épisode →</a>'
            f'<a class="internal" href="{page}">Tous les épisodes ({len(eps)})</a></p></article>')


# ---------- expériences ----------

def experiences(arts):
    dom = json.loads((ROOT / "scripts" / "domaines-experiences.json").read_text(encoding="utf-8"))
    xs = []
    for a in arts:
        if "physique" in a["tags"]:
            t = a_tester(a["body"])
            if t:
                c = cote_cours(a["body"])
                xs.append(dict(a, domaine=dom.get(a["date"]) or domaine_de(c), tester=t, cours=c))
    xs.sort(key=lambda x: x["date"], reverse=True)
    lignes = ["---\ntitle: Physique du quotidien\ndescription: Les phénomènes du quotidien expliqués par le Digest, avec une expérience à faire et le chapitre d'agrég concerné.\n---\n",
              AUTO, '<div class="cdd-orn cdd-orn-nord cdd-orn-short"></div>\n',
              f"Les {len(xs)} phénomènes de la rubrique Physique du quotidien, chacun avec une expérience à faire "
              "et, depuis décembre, le chapitre d'agrég qui l'explique. Chaque carte renvoie à l'article du Digest.\n"]
    presents = [d for d in DOMAINES if any(x["domaine"] == d for x in xs)]
    lignes.append('<p class="cdd-chips">' + "".join(
        f'<a href="#{ancre(d)}">{e(d)} ({sum(x["domaine"] == d for x in xs)})</a>' for d in presents)
        + ('<a href="#par-chapitre">Par chapitre d\'agrég</a>' if any(x["cours"] for x in xs) else "") + "</p>\n")
    for d in presents:
        lignes.append(f'<h2 id="{ancre(d)}">{e(d)}</h2>\n<ul class="cdd-xp">')
        for x in (x for x in xs if x["domaine"] == d):
            cours = f'<span class="cours">{e(x["cours"])}</span>' if x["cours"] else ""
            lignes.append(f'<li><a class="internal" href="{x["url"]}">{e(x["title"])}</a>{cours}'
                          f'<p>{e(x["tester"])}</p><small>Digest du {date_courte(x["date"])}</small></li>')
        lignes.append("</ul>\n")
    chap = {}
    for x in xs:
        if x["cours"]:
            chap.setdefault(x["cours"], []).append(x)
    if chap:
        lignes.append('<h2 id="par-chapitre">Par chapitre d\'agrég</h2>\n<ul class="cdd-chap">')
        for c in sorted(chap, key=lambda c: (not c.startswith("Phys"), [int(n) if n.isdigit() else n for n in re.split(r"(\d+)", c)])):
            liens = " · ".join(f'<a class="internal" href="{x["url"]}">{e(x["title"])}</a>' for x in chap[c])
            lignes.append(f'<li><span class="c">{e(c)}</span>{liens}</li>')
        lignes.append("</ul>\n")
    (CONTENT / "Experiences").mkdir(exist_ok=True)
    (CONTENT / "Experiences" / "index.md").write_text("\n".join(lignes), encoding="utf-8")
    return xs


def ancre(s):
    s = s.lower().replace("&", "et")
    s = re.sub(r"[^a-zàâçéèêëîïôûùüÿœ0-9]+", "-", s).strip("-")
    return s


# ---------- éphéméride ----------

def ephemeride(arts):
    items = [a for a in arts if "ca-s-est-passe" in a["tags"] and a.get("jour")]
    par_jour = {}
    for a in items:
        par_jour.setdefault(a["jour"], []).append(a)
    for j in par_jour:
        par_jour[j].sort(key=lambda a: int(a.get("annee") or 99999))
    lignes = ["---\ntitle: Ça s'est passé…\ndescription: Les « Histoire, ce jour-là » et les anniversaires du Digest, rangés par jour de l'année.\n---\n",
              AUTO, '<div class="cdd-orn cdd-orn-japon cdd-orn-short"></div>\n',
              f"Les « Histoire, ce jour-là » et les anniversaires de naissance du Digest, rangés par jour de l'année, quelle que soit l'année : "
              f"{len(items)} événements sur {len(par_jour)} jours pour l'instant. Le calendrier se remplit au fil des numéros.\n"]
    mois_courant = None
    for j in sorted(par_jour):
        m = int(j[:2])
        if m != mois_courant:
            if mois_courant is not None:
                lignes.append("")
            lignes.append(f"## {MOIS[m - 1].capitalize()}\n")
            mois_courant = m
        lignes.append(f'<section class="cdd-jour" id="j-{j}"><h3>{jour_lisible(j)}</h3><ul class="cdd-eph">')
        for a in par_jour[j]:
            lignes.append(eph_li(a))
        lignes.append("</ul></section>\n")
    (DIGEST / "Ephemeride.md").write_text("\n".join(lignes), encoding="utf-8")
    return par_jour


def eph_li(a):
    return (f'<li><span class="an">{e(annee_lisible(a.get("annee")) or "—")}</span>'
            f'<a class="internal" href="{a["url"]}">{e(sans_date(a["title"]))}</a></li>')


# ---------- page du Digest ----------

def page_digest(arts, numeros, url, par_jour, feuil, xs):
    dates = [p.stem for p in numeros]
    der = dates[-1]
    originaux = {p.stem for p in numeros if "digest/original" in p.read_text(encoding="utf-8")}
    der_arts = sorted((a for a in arts if a["date"] == der), key=rang)
    compte = {t: sum(t in a["tags"] for a in arts) for t, _, _ in RUBRIQUES}

    L = ["---\ntitle: Le Digest\ndescription: Mon journal du matin, rangé par numéro, par rubrique et par date.\n---\n", AUTO]
    L.append('<div class="cdd-digest-tete">'
             '<p class="cdd-kicker">Chaque matin, un numéro</p>'
             '<span class="cdd-orn cdd-orn-nord cdd-orn-short"></span>'
             "<p>Mon journal du matin : l'actualité, les sciences, un peu de physique à tester, l'histoire, des jeux, "
             f"de la science-fiction et un dossier. {len(dates)} numéros depuis le {jour_lisible(dates[0][5:])} {dates[0][:4]}.</p>"
             '<button type="button" class="cdd-cherche" onclick="document.querySelector(\'.search-button\')?.click()">'
             "Chercher dans le Digest…</button></div>\n")

    # dernier numéro + rubriques
    L.append('<div class="cdd-deux">')
    L.append(f'<section class="cdd-dernier"><p class="cdd-kicker">Le dernier numéro</p>'
             f'<h2 id="dernier-numero">{date_longue(der)}</h2><ul class="cdd-liste">')
    for a in der_arts:
        L.append(f'<li><span class="rub">{e(COURT.get(a["tags"][0], ""))}</span>'
                 f'<a class="internal" href="{a["url"]}">{e(a["title"])}</a></li>')
    L.append(f'</ul><p><a class="internal" href="{url[DIGEST / (der + ".md")]}">Lire le numéro en entier →</a></p></section>')
    L.append('<aside class="cdd-rubriques"><h3>Par rubrique</h3><ul>')
    for t, lib, _ in RUBRIQUES:
        if t.startswith("feuilleton"):
            continue
        href = f"/tags/digest/{t}"
        if t == "ca-s-est-passe":
            href = url[DIGEST / "Ephemeride.md"]
        L.append(f'<li><a class="internal" href="{href}"><span>{e(lib)}</span><b>{compte[t]}</b></a></li>')
        if t == "ca-s-est-passe":
            nb = sum(len(v) for v in feuil.values())
            L.append(f'<li><a class="internal" href="{url[CONTENT / "Feuilletons/index.md"]}"><span>Feuilletons</span><b>{nb}</b></a></li>')
    L.append(f'<li><a class="internal" href="{url[CONTENT / "Experiences/index.md"]}"><span>Expériences à tester</span><b>{len(xs)}</b></a></li>')
    L.append("</ul></aside></div>\n")

    # éphéméride du jour du dernier numéro
    jour = der[5:]
    jours = sorted(par_jour)
    eph_url = url[DIGEST / "Ephemeride.md"]
    if jour in par_jour:
        i = jours.index(jour)
        prev = jours[i - 1] if i > 0 else None
        L.append(f'<section class="cdd-creme"><p class="cdd-kicker">Éphéméride</p>'
                 f'<h2 id="ca-s-est-passe">Ça s\'est passé un {jour_lisible(jour)}</h2>'
                 "<p>Les « Histoire, ce jour-là » et les anniversaires, rangés par jour de l'année, quelle que soit l'année.</p>"
                 '<ul class="cdd-eph">' + "".join(eph_li(a) for a in par_jour[jour]) + "</ul>"
                 '<p class="cdd-liens">'
                 + (f'<a class="internal" href="{eph_url}#j-{prev}">← {jour_lisible(prev)}</a>' if prev else "")
                 + f'<a class="internal" href="{eph_url}">Tous les jours de l\'année →</a></p></section>\n')

    # calendrier
    L.append('<h2 id="tous-les-numeros">Tous les numéros</h2>\n')
    L.append('<div class="cdd-calendriers">')
    mois = sorted({d[:7] for d in dates})
    for ym in reversed(mois):
        y, m = (int(x) for x in ym.split("-"))
        L.append(f'<div class="cdd-cal"><h3>{MOIS[m - 1].capitalize()} {y}</h3><div class="grille">'
                 + "".join(f"<b>{j}</b>" for j in "LMMJVSD"))
        premier = datetime.date(y, m, 1)
        L.append("<span></span>" * premier.weekday())
        nb = (datetime.date(y + (m == 12), m % 12 + 1, 1) - premier).days
        for d in range(1, nb + 1):
            iso = f"{ym}-{d:02d}"
            if iso in dates:
                cls = "num"
                L.append(f'<a class="{cls}" href="{url[DIGEST / (iso + ".md")]}" title="{date_longue(iso)}">{d}</a>')
            else:
                L.append(f"<span>{d}</span>")
        L.append("</div></div>")
    L.append("</div>\n")
    (DIGEST / "index.md").write_text("\n".join(L), encoding="utf-8")


# ---------- pages de rubrique (titres des pages de tag) ----------

def pages_tags():
    d = CONTENT / "tags" / "digest"
    d.mkdir(parents=True, exist_ok=True)
    for t, lib, _ in RUBRIQUES:
        (d / f"{t}.md").write_text(f"---\ntitle: \"Le Digest : {lib}\"\n---\n\nTous les articles de la rubrique {lib}, du plus récent au plus ancien.\n",
                                   encoding="utf-8")
    # anciennes rubriques fusionnées ou séparées
    for vieux in ("jeux", "histoire"):
        p = d / f"{vieux}.md"
        if p.exists():
            p.unlink()


# ---------- accueil ----------

def accueil(feuil, xs, url):
    p = CONTENT / "index.md"
    text = p.read_text(encoding="utf-8")
    cartes = "".join(carte_feuilleton(t, n, feuil[t], url) for t, n, _, _ in FEUILLETONS)
    xp = "".join(f'<li><span class="dom">{e(x["domaine"])}</span><a class="internal" href="{x["url"]}">{e(x["title"])}</a>'
                 f'<small>Digest du {date_courte(x["date"])}</small></li>' for x in xs[:3])
    bloc = ("<!-- auto:accueil -->\n"
            "## Les feuilletons\n\n"
            '<div class="cdd-orn cdd-orn-egypte cdd-orn-short"></div>\n\n'
            f'<div class="cdd-duo">{cartes}</div>\n\n'
            "## Expériences à tester\n\n"
            '<div class="cdd-orn cdd-orn-nord cdd-orn-short"></div>\n\n'
            f'<ul class="cdd-xp cdd-xp-trois">{xp}</ul>\n\n'
            f'<p><a class="internal" href="{url[CONTENT / "Experiences/index.md"]}">Les {len(xs)} expériences, par domaine →</a></p>\n'
            "<!-- /auto:accueil -->")
    if "<!-- auto:accueil -->" in text:
        text = re.sub(r"<!-- auto:accueil -->.*?<!-- /auto:accueil -->", lambda m: bloc, text, flags=re.S)
    else:
        text = text.replace("## L'entretien du jour", bloc + "\n\n## L'entretien du jour", 1)
    p.write_text(text, encoding="utf-8")


def main():
    (CONTENT / "Feuilletons").mkdir(exist_ok=True)
    arts, numeros, url = charger()
    feuil = feuilletons(arts, url)
    arts, numeros, url = charger()  # relire les épisodes après ajout des liens
    xs = experiences(arts)
    par_jour = ephemeride(arts)
    page_digest(arts, numeros, url, par_jour, feuil, xs)
    pages_tags()
    accueil(feuil, xs, url)
    print(f"{len(numeros)} numéros, {len(arts)} articles, {sum(len(v) for v in feuil.values())} épisodes, "
          f"{len(xs)} expériences, {sum(len(v) for v in par_jour.values())} événements sur {len(par_jour)} jours")


if __name__ == "__main__":
    main()
