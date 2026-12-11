"""Côté ordinateur de Sophie : met dans une archive les notes du vault qui peuvent être publiées.

Usage : python3 -I paquet_vault.py "<chemin du vault>"   -> <vault>/.synchro/paquet.tar.gz

Seuls les dossiers listés dans DOSSIERS partent ; les images ne partent que si une note
de ces dossiers les affiche. Le tri fin (notes vides, « publier: non ») est refait sur le site.
"""
import pathlib
import re
import sys
import tarfile

DOSSIERS = ["Explorations/Livres", "Explorations/Animé", "Explorations/Jeux vidéos", "projets", "Le Digest"]
EXCLUS = {"À écrire", "_anciennes versions", "_publication", ".synchro"}
IMAGES = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg"}

v = pathlib.Path(sys.argv[1])
out = v / ".synchro"
out.mkdir(exist_ok=True)
notes, voulues = [], set()
for d in DOSSIERS:
    for p in (v / d).rglob("*.md"):
        if EXCLUS & set(p.relative_to(v).parts):
            continue
        notes.append(p)
        for m in re.finditer(r"!\[\[([^\]|#]+)", p.read_text(encoding="utf-8", errors="replace")):
            voulues.add(pathlib.Path(m.group(1)).name)
images = [p for p in v.rglob("*") if p.suffix.lower() in IMAGES and p.name in voulues
          and ".obsidian" not in p.parts and ".synchro" not in p.parts]
with tarfile.open(out / "paquet.tar.gz", "w:gz") as tar:
    for p in notes:
        tar.add(p, arcname=str(p.relative_to(v)))
    for p in images:
        tar.add(p, arcname="_images/" + p.name)
print(f"{len(notes)} notes, {len(images)} images -> {out / 'paquet.tar.gz'}")
