"""Ajoute le menu du site en haut de chaque page construite par Quartz.

Usage : python3 -I scripts/menu.py public
"""
import pathlib
import re
import sys
import urllib.parse

CADENAS = ('<svg aria-hidden="true" width="12" height="14" viewBox="0 0 14 16" fill="none" stroke="currentColor" stroke-width="1.6">'
           '<rect x="1.5" y="7" width="11" height="8" rx="1.5"></rect><path d="M4 7V4.5a3 3 0 0 1 6 0V7"></path></svg>')

# (libellé, lien, préfixe de slug qui rend l'entrée « courante »)
ENTREES = [
    ("Territoires", "/#les-territoires", None),
    ("L'aventure de l'agrég", "/l'observatoire/", "l'observatoire"),
    ("Le Digest", "/le-digest/", "le-digest"),
    ("Feuilletons", "/feuilletons/", "feuilletons"),
    ("Physique du quotidien", "/experiences/", "experiences"),
    ("Parcours Nebula", "/parcours-nebula/", "parcours-nebula"),
    ("L'entretien du jour", "/jardin/entretiens/", "jardin/entretiens"),
    ("Qui suis-je ?", "/jardin/qui-suis-je", "jardin/qui-suis-je"),
]


def menu(slug):
    items = []
    for lib, href, prefixe in ENTREES:
        cur = prefixe and (slug == prefixe or slug.startswith(prefixe + "/"))
        if prefixe == "le-digest" and slug.startswith("le-digest/articles"):
            cur = True
        aria = ' aria-current="page"' if cur else ""
        icone = CADENAS if lib.startswith("Qui suis-je") else ""
        h = urllib.parse.quote(href, safe="/#'")
        items.append(f'<li><a href="{h}"{aria}>{icone}{lib}</a></li>')
    return ('<nav class="cdd-nav" aria-label="Menu du site" style="display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:.4rem 1.2rem"><a class="logo" href="/">✦ C·d·D</a>'
            f'<ul style="display:flex;flex-wrap:wrap;gap:.2rem 1.3rem;list-style:none;margin:0;padding:0">{"".join(items)}</ul></nav>')


def main(dossier):
    n = 0
    for p in pathlib.Path(dossier).rglob("*.html"):
        t = p.read_text(encoding="utf-8")
        if 'class="cdd-nav"' in t or '<div class="page-header">' not in t:
            continue
        m = re.search(r'data-slug="([^"]*)"', t)
        slug = m.group(1) if m else ""
        t = t.replace('<div class="page-header">', '<div class="page-header">' + menu(slug), 1)
        p.write_text(t, encoding="utf-8")
        n += 1
    print(f"menu ajouté à {n} pages")


if __name__ == "__main__":
    main(sys.argv[1])
