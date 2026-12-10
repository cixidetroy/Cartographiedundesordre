#!/usr/bin/env bash
# Construit le site : copie le contenu, chiffre les notes privées dans la copie, puis lance Quartz.
set -euo pipefail
cd "$(dirname "$0")/.."
rm -rf build-content && cp -r content build-content
python3 scripts/prive.py build-content
npx quartz build -d build-content "$@"
# Traduction de l'écran du code (le plugin n'existe qu'en anglais)
sleep 3
if [ -d public ]; then
  grep -rlE "This page is encrypted|Incorrect password" public | while read -r f; do
    sed -i -e 's/This page is encrypted\. Enter the password to view its content\./Cette page est protégée. Entre le code pour la lire./g' \
           -e 's/placeholder="Password"/placeholder="Code"/g' \
           -e 's/"Unlock"/"Ouvrir"/g' -e 's/>Unlock</>Ouvrir</g' \
           -e 's/Decrypting\\\\u2026/Ouverture…/g' -e 's/Decrypting\\u2026/Ouverture…/g' \
           -e 's/Incorrect password\. Please try again\./Ce n’est pas le bon code. Réessaie./g' "$f"
  done
fi
# Menu du site en haut de chaque page
if [ -d public ]; then
  python3 -I scripts/menu.py public
fi
