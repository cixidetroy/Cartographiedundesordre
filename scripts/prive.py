"""Avant la construction : ajoute le mot de passe (variable SITE_PASSWORD) aux notes marquées « prive: true ».
Le mot de passe n'est jamais écrit dans le vault ni dans le dépôt : seulement dans la copie de construction."""
import os, pathlib, sys
pw = os.environ.get("SITE_PASSWORD")
if not pw:
    sys.exit("SITE_PASSWORD manquant : construction arrêtée pour ne rien publier en clair.")
n = 0
root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "content")
for p in root.rglob("*.md"):
    t = p.read_text(encoding="utf-8")
    if not t.startswith("---\n"):
        continue
    head, sep, body = t[4:].partition("\n---")
    if any(l.strip() in ("prive: true", "prive: oui") for l in head.splitlines()):
        lines = [l for l in head.splitlines() if not l.startswith(("password:", "stealth:", "unlisted:"))]
        lines += [f'password: "{pw}"', "unlisted: true"]
        p.write_text("---\n" + "\n".join(lines) + sep + body, encoding="utf-8")
        n += 1
print(f"{n} note(s) privée(s) chiffrée(s)")
