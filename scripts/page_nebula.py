"""Construit content/Parcours Nebula/index.md à partir des notes annuelles « Prix Nebula AAAA »
(tableau entre <!-- parcours --> et <!-- /parcours -->), synchronisées depuis le vault.
Usage : python3 -I scripts/page_nebula.py"""
import html
import json
import pathlib
import re
import subprocess
import urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
SOURCE = CONTENT / "La Bibliothèque" / "Prix nebula"
ARTICLES = CONTENT / "Le Digest" / "Articles"
SORTIE = CONTENT / "Parcours Nebula" / "index.md"

ORDRE = ["Nouvelle courte", "Nouvelle longue", "Roman court", "Roman", "Scénario (film, série)",
         "Prix Ray-Bradbury (film, série)", "Prix Andre-Norton (jeunesse)", "Scénario de jeu"]
COURT = {"Scénario (film, série)": "Scénario", "Prix Ray-Bradbury (film, série)": "Film, série",
         "Prix Andre-Norton (jeunesse)": "Jeunesse", "Scénario de jeu": "Jeu"}
FAIT = {"lu", "vu", "joué", "joue"}
ECRITES = ORDRE[:4]


def e(s):
    return html.escape(s, quote=True)


def slugs(paths):
    rel = [str(p.relative_to(CONTENT)) for p in paths]
    if not rel:
        return {}
    out = subprocess.run(["node", str(ROOT / "scripts" / "slugs.mjs")], input="\n".join(rel),
                         capture_output=True, text=True, check=True).stdout
    table = json.loads(out)
    return {p: "/" + urllib.parse.quote(table[r], safe="/'(),!*-._~«»") for p, r in zip(paths, rel)}


def charger():
    oeuvres, notes_annee = [], {}
    for p in sorted(SOURCE.rglob("*.md")):
        t = p.read_text(encoding="utf-8")
        m = re.search(r"<!-- parcours -->(.*?)<!-- /parcours -->", t, re.S)
        an = re.search(r"Prix Nebula (\d{4})$", p.stem)
        if not m or not an:
            continue
        an = int(an.group(1))
        notes_annee[an] = p
        for ligne in m.group(1).splitlines():
            c = [x.strip() for x in ligne.strip().strip("|").split("|")]
            if len(c) < 7 or c[0] in ("Catégorie", "") or set(c[0]) <= set("-: "):
                continue
            fiche = re.search(r"\[\[([^\]|#]+)", c[6])
            oeuvres.append({"an": an, "cat": c[0], "vo": c[1], "fr": c[2], "aut": c[3],
                            "statut": c[4].lower(), "note": c[5], "fiche": fiche.group(1) if fiche else ""})
    rang = {c: i for i, c in enumerate(ORDRE)}
    oeuvres.sort(key=lambda o: (o["an"], rang.get(o["cat"], 99)))
    return oeuvres, notes_annee


def liens_digest(oeuvres):
    """Le Digest numérote les œuvres des quatre catégories écrites, dans l'ordre chronologique."""
    arts = {}
    for p in ARTICLES.glob("*Parcours Nebula n° *.md"):
        n = re.search(r"Parcours Nebula n° (\d+)", p.name)
        if n:
            arts[int(n.group(1))] = p
    n = 0
    for o in oeuvres:
        if o["cat"] in ECRITES:
            n += 1
            o["digest"] = arts.get(n)
    return [p for p in arts.values()]


def titre(o):
    t = o["fr"] or o["vo"]
    return t


def main():
    oeuvres, notes_annee = charger()
    if not oeuvres:
        print("aucune note annuelle trouvée")
        return
    digests = liens_digest(oeuvres)
    fiches = {}
    for p in CONTENT.rglob("*.md"):
        fiches.setdefault(p.stem, p)
    besoin = [fiches[o["fiche"]] for o in oeuvres if o["fiche"] in fiches] + digests + list(notes_annee.values())
    url = slugs(list(dict.fromkeys(besoin)))

    def a_href(o):
        if o["fiche"] in fiches:
            return url[fiches[o["fiche"]]]
        return ""

    faits = [o for o in oeuvres if o["statut"] in FAIT]
    total = len(oeuvres)
    fil = [o for o in oeuvres if o["statut"] not in FAIT and o["statut"] != "abandonné"]
    en_cours = [o for o in oeuvres if o["statut"] == "en cours"]
    envies = [o for o in oeuvres if o["statut"] == "envie"]
    # « fil » : jusqu'où la lecture chronologique est allée sans trou
    prochain = fil[0] if fil else None
    libres = [o for o in faits if prochain and (o["an"], ORDRE.index(o["cat"]) if o["cat"] in ORDRE else 99)
              > (prochain["an"], ORDRE.index(prochain["cat"]) if prochain["cat"] in ORDRE else 99)]

    def carte(o, kicker):
        h = a_href(o)
        t = e(titre(o))
        t = f'<a class="internal" href="{h}">{t}</a>' if h else t
        vo = f'<span class="vo">{e(o["vo"])}</span>' if o["fr"] and o["fr"] != o["vo"] else ""
        dg = f' · <a class="internal" href="{url[o["digest"]]}">dans le Digest</a>' if o.get("digest") else ""
        return (f'<li><span class="k">{e(kicker)}</span><span class="t">{t}</span>{vo}'
                f'<span class="m">{e(o["aut"])} · {e(COURT.get(o["cat"], o["cat"]))} {o["an"]}{dg}</span></li>')

    L = ["---", "title: Parcours Nebula",
         "description: Lire, regarder et jouer tous les lauréats du prix Nebula, depuis 1965.", "---", "",
         "<!-- Page construite par scripts/page_nebula.py : ne pas la modifier à la main. -->", ""]
    pct = round(100 * len(faits) / total)
    L.append(f'<div class="cdd-digest-tete"><p class="cdd-kicker">Un prix, soixante ans</p>'
             f'<span class="cdd-orn cdd-orn-nord cdd-orn-short"></span>'
             f'<p>Je découvre tous les lauréats du prix Nebula, depuis le premier : romans, nouvelles, films, séries, jeux, '
             f'livres jeunesse. Une partie dans l\'ordre chronologique, une partie au gré de mes envies.</p></div>')
    L.append(f'<div class="cdd-neb-total"><span class="n">{len(faits)}</span><span class="sur">/ {total} œuvres découvertes</span>'
             f'<span class="barre"><span style="width:{pct}%"></span></span></div>')
    L.append('<ul class="cdd-neb-cats">')
    for c in ORDRE:
        tous = [o for o in oeuvres if o["cat"] == c]
        if tous:
            f = sum(o["statut"] in FAIT for o in tous)
            L.append(f'<li><span class="c">{e(COURT.get(c, c))}</span><span class="v">{f} / {len(tous)}</span>'
                     f'<span class="barre"><span style="width:{round(100 * f / len(tous))}%"></span></span></li>')
    L += ["</ul>", ""]

    L.append('<h2 id="fil">Le fil chronologique</h2>')
    if prochain:
        L.append('<ul class="cdd-neb-liste">' + carte(prochain, "Prochaine étape")
                 + "".join(carte(o, "Ensuite") for o in fil[1:4]) + "</ul>")
    if en_cours:
        L.append('<h2 id="en-cours">En cours</h2>')
        L.append('<ul class="cdd-neb-liste">' + "".join(carte(o, "En cours") for o in en_cours) + "</ul>")
    L.append('<h2 id="libre">La partie libre</h2>')
    if envies:
        L.append('<ul class="cdd-neb-liste">' + "".join(carte(o, "Envie") for o in envies) + "</ul>")
    if libres:
        L.append('<p>Déjà découvertes hors du fil :</p>')
        L.append('<ul class="cdd-neb-liste">' + "".join(
            carte(o, f'{o["note"]}/10' if o["note"] else o["statut"].capitalize()) for o in libres) + "</ul>")
    if not envies and not libres:
        L.append("<p>Rien pour l'instant.</p>")
    L.append("")

    L.append('<h2 id="annees">Année par année</h2>')
    for d in range(1960, 2030, 10):
        ans = sorted({o["an"] for o in oeuvres if d <= o["an"] < d + 10})
        if not ans:
            continue
        nd = [o for o in oeuvres if d <= o["an"] < d + 10]
        fd = sum(o["statut"] in FAIT for o in nd)
        L.append(f'<details class="cdd-neb-dec"><summary>Années {d} <span>{fd} / {len(nd)}</span></summary>')
        for an in ans:
            na = notes_annee.get(an)
            h = f'<a class="internal" href="{url[na]}">{an}</a>' if na in url else str(an)
            L.append(f'<h3>{h}</h3><table class="cdd-neb-table"><tbody>')
            for o in (x for x in oeuvres if x["an"] == an):
                s = o["statut"]
                cl = "fait" if s in FAIT else ("cours" if s in ("en cours", "envie") else ("aband" if s == "abandonné" else "afaire"))
                hr = a_href(o)
                t = e(titre(o))
                t = f'<a class="internal" href="{hr}">{t}</a>' if hr else t
                dg = f' <a class="internal dg" href="{url[o["digest"]]}">Digest</a>' if o.get("digest") else ""
                note = f'{e(o["note"])}/10' if o["note"] else ""
                L.append(f'<tr class="{cl}"><td class="c">{e(COURT.get(o["cat"], o["cat"]))}</td>'
                         f'<td class="t">{t}<span class="a">{e(o["aut"])}</span></td>'
                         f'<td class="s">{e(s)}{dg}</td><td class="n">{note}</td></tr>')
            L.append("</tbody></table>")
        L.append("</details>")
    L.append("")
    L.append('<p class="cdd-neb-src">Liste des lauréats : SFWA et Wikipédia, vérifiée en décembre 2026. '
             "Le prix porte l'année de parution des œuvres ; il est remis l'année suivante.</p>")
    SORTIE.parent.mkdir(parents=True, exist_ok=True)
    SORTIE.write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"Parcours Nebula : {len(faits)}/{total} œuvres, {len(notes_annee)} années")


if __name__ == "__main__":
    main()
