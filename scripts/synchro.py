"""Côté site : recopie dans content/ les notes extraites du paquet du vault.

Usage : python3 -I scripts/synchro.py <dossier extrait> [--init]

- Une note vide, ou dont les propriétés disent « publier: non », ne part pas.
- Un fichier publié par la synchro puis supprimé du vault est retiré du site.
  Les fichiers que la synchro n'a jamais écrits (pages d'accueil des rubriques,
  images du site…) ne sont jamais touchés.
- Les numéros du Digest nouveaux ou modifiés sont découpés en articles, puis les
  pages construites (page du Digest, feuilletons…) sont regénérées.
--init : premier passage, enregistre comme « publiés par la synchro » les fichiers
         du site qui existent aussi dans le vault, sans rien écrire.
"""
import json
import pathlib
import re
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
MANIFESTE = ROOT / "scripts" / "synchro-manifeste.json"

# Du plus précis au plus général : le premier qui correspond gagne.
CORRESPONDANCES = [
    ("Explorations/Jeux vidéos/Claude outputs", None),  # notes de travail : jamais publiées
    ("Explorations/Jeux vidéos", "L'Atelier/Jeux vidéo"),
    ("Explorations/Livres", "La Bibliothèque"),
    ("Explorations/Animé", "La Salle obscure"),
    ("projets", "L'Atelier/Go"),
]
IMAGES_SITE = CONTENT / "_images" / "obsidian"


def privee(texte):
    if not texte.strip():
        return True
    m = re.match(r"---\n(.*?)\n---", texte, re.S)
    return bool(m and re.search(r"^publier:\s*(non|false|no)\s*$", m.group(1), re.M | re.I))


def cible(rel):
    for src, dst in CORRESPONDANCES:
        if rel == src or rel.startswith(src + "/"):
            return dst + rel[len(src):] if dst else None
    return None


def main():
    src = pathlib.Path(sys.argv[1])
    init = "--init" in sys.argv
    manifeste = set(json.loads(MANIFESTE.read_text(encoding="utf-8"))) if MANIFESTE.exists() else set()
    publies, ecrits, ignores = set(), [], []

    for p in sorted(src.rglob("*.md")):
        rel = p.relative_to(src).as_posix()
        if rel.startswith("Le Digest/"):
            continue
        dst = cible(rel)
        if not dst:
            continue
        texte = p.read_text(encoding="utf-8", errors="replace")
        if privee(texte):
            ignores.append(rel)
            continue
        publies.add(dst)
        f = CONTENT / dst
        if init:
            continue
        if not f.exists() or f.read_text(encoding="utf-8", errors="replace") != texte:
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(texte, encoding="utf-8")
            ecrits.append(dst)

    if init:
        manifeste = {d for d in publies if (CONTENT / d).exists()}
        MANIFESTE.write_text(json.dumps(sorted(manifeste), ensure_ascii=False, indent=0), encoding="utf-8")
        print(f"init : {len(manifeste)} fichiers enregistrés")
        return

    retires = []
    for d in sorted(manifeste - publies):
        f = CONTENT / d
        if f.exists():
            f.unlink()
            retires.append(d)

    # images affichées par les notes
    img_src = src / "_images"
    images = []
    if img_src.exists():
        IMAGES_SITE.mkdir(parents=True, exist_ok=True)
        for p in img_src.iterdir():
            f = IMAGES_SITE / p.name
            if not f.exists() or f.read_bytes() != p.read_bytes():
                shutil.copyfile(p, f)
                images.append(p.name)

    # numéros du Digest
    digest = []
    for p in sorted((src / "Le Digest").glob("*.md")):
        texte = p.read_text(encoding="utf-8", errors="replace")
        if privee(texte) or not re.match(r"\d{4}-\d{2}-\d{2}\.md$", p.name):
            continue
        f = CONTENT / "Le Digest" / p.name
        if not f.exists() or f.read_text(encoding="utf-8", errors="replace") != texte:
            f.write_text(texte, encoding="utf-8")
            subprocess.run(["python3", "-I", str(ROOT / "scripts" / "split_digest.py"), str(f),
                            str(CONTENT / "Le Digest" / "Articles")], check=True, capture_output=True)
            digest.append(p)
    subprocess.run(["python3", "-I", str(ROOT / "scripts" / "pages_digest.py")], check=True, capture_output=True)
    subprocess.run(["python3", "-I", str(ROOT / "scripts" / "page_nebula.py")], check=True, capture_output=True)

    MANIFESTE.write_text(json.dumps(sorted(publies), ensure_ascii=False, indent=0),
                         encoding="utf-8")
    print(json.dumps({"notes_ecrites": ecrits, "notes_retirees": retires, "images": images,
                      "numeros_digest": [p.name for p in digest], "notes_privees_ou_vides": len(ignores)},
                     ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
