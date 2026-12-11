"""Retire des numéros du Digest les mentions « réécrit » / « d'origine ».

Usage : python3 -I nettoie_mentions.py FICHIER.md [...]
"""
import re
import sys

for p in sys.argv[1:]:
    t = open(p, encoding="utf-8").read()
    avant = t
    t = re.sub(r"^  - digest/(réécrit|original)\n", "", t, flags=re.M)
    t = re.sub(r"^version: .*\n", "", t, flags=re.M)
    # encadré d'information placé juste après le titre, et le séparateur qui le suit
    t = re.sub(r"\n> \[!info\] Numéro[^\n]*\n(>[^\n]*\n)*\s*(---\n)?", "\n", t, count=1)
    # pied de page
    t = re.sub(r"^(\*Le Digest — numéro du [^,*(]+?)\s*(\([^)]*\))?(,[^*]*)?\.\*$", r"\1.*", t, flags=re.M)
    if t != avant:
        open(p, "w", encoding="utf-8").write(t)
        print("nettoyé :", p)
