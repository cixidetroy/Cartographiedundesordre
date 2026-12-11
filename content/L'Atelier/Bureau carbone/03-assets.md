---
tags:
  - creation/valise-2100
---
# Valise 2100 — Liste des assets

*12 novembre 2026 · Sophie. Les schémas (écran, formes des objets, poses du chat) sont dans le doc en ligne : https://claude.ai/artifact/JJnPnvmpyYQ52cFcSppvQ1. Le suivi (responsable, statut) se fait dans le Google Sheet : https://docs.google.com/spreadsheets/d/1AzK5JsHFVLCd2-9Ksb5NnwnZpUhBLNdHBAj8P7d3Kbs/edit*

## En bref

Pour l'étape 1 (la chambre sur Terre), il faut environ 57 images : 4 décors et écrans, 18 objets en deux versions (36), 3 poses du chat et 14 éléments d'interface.

- **Résolution de référence** : 1280 × 800. La chambre occupe les 2/3 gauche (environ 853 px), la valise le 1/3 droit (environ 427 px).
- **Taille d'une case de valise** : 90 à 96 px suggérés, à confirmer avec le dev. Un objet de 2 × 3 cases fait donc environ 192 × 288 px.
- **La direction artistique** est dans 01-concept.md ; **les règles** dans 02-spec-unity.md.

## Décors et écrans (4)

- [ ] **Chambre 2100**, vue à la première personne, point de vue fixe · environ 853 × 800 px. Le lit et les meubles doivent laisser de la place pour poser les 18 objets.
- [ ] **Fond de la valise** avec la grille 4 × 4 vue du dessus · environ 427 × 800 px, grille d'environ 384 × 384 px.
- [ ] **Écran d'intro** : les règles et un bouton « Commencer ».
- [ ] **Écran de fin** : le détail du score et un bouton « Rejouer ».

## Les 18 objets (36 images)

Chaque objet existe en deux versions : **dans la chambre** (posé sur un meuble, sa forme en cases est cachée) et **dans la valise** (vu du dessus, il remplit exactement ses cases). La version valise est tournée par le jeu (molette) : un seul dessin par objet suffit.

| Objet | Liste | Forme (cases) | Propriété |
|---|---|---|---|
| Combinaison spatiale | Prioritaire | Rectangle 2 × 3 (6) | Lourd |
| Vêtements | Prioritaire | L (4) | — |
| Gadget IA | Prioritaire | Carré 2 × 2 (4) | Électronique, rien dessus |
| Téléphone | Prioritaire | 1 case | Électronique |
| Album photo | Prioritaire | 1 × 2 (2) | Fragile |
| Passeport | Prioritaire | 1 case | Rien dessus |
| Chaussures | Bonus | Carré 2 × 2 (4) | Lourd |
| Pull | Bonus | Ligne de 3 (3) | — |
| Oreiller de voyage | Bonus | Carré 2 × 2 (4) | — |
| Lettre manuscrite | Bonus | 1 case | — |
| Doudou | Bonus | Petit L (3) | — |
| Bocal de terre | Bonus | 1 case | Fragile |
| Gourde | Bonus | 2 × 1 (2) | Liquide |
| Croquettes du chat | Bonus | T (4) | Lourd |
| Livre papier | Bonus | 2 × 1 (2) | Lourd |
| Casque audio | Bonus | Petit L (3) | Électronique |
| Chargeur | Bonus | 1 case | Électronique |
| Trousse de toilette | Bonus | 1 × 2 (2) | Liquide |

## Le chat (3 + option)

Le chat saute dans la valise après 20 s, puis toutes les 18 s. Il se couche sur 2 cases voisines, ou sur 1 case s'il n'y a pas la place.

- [ ] **Dans la chambre**
- [ ] **Couché sur 2 cases**, dans le sens horizontal (le jeu le tourne si besoin) · ≈ 192 × 96 px
- [ ] **En boule sur 1 case** · ≈ 96 × 96 px
- [ ] En option : **le saut**, quelques images d'animation

## Interface (14)

- [ ] **Chrono**, version normale
- [ ] **Chrono en rouge**, sous 15 s
- [ ] **Score**, dans un coin de la chambre
- [ ] **To-do list** des 6 prioritaires (seulement eux : les bonus ne sont pas listés)
- [ ] **Gadget IA** : la petite icône qui parle
- [ ] **Bulle de message** : refus, contrainte, chat. Courte, près de la valise
- [ ] **Pictos des propriétés**, 5 : lourd, fragile, liquide, électronique, rien dessus
- [ ] **Boutons**, 3 : « Commencer », « Rejouer », « Fermer la valise » (ce dernier reste à confirmer dans la spec)
- [ ] **Curseur main**, si vous en voulez un

## Version courte : le minimum jouable (≈ 28 images)

Si le temps manque, ces coupes ramènent la liste à environ 28 images sans rien changer au jeu.

| Asset | Version complète | Minimum jouable | Comment |
|---|---|---|---|
| Objets | 36 (chambre + valise) | 18 | Un seul sprite par objet, agrandi pour remplir ses cases dans la valise |
| Décors et écrans | 4 | 2 | Chambre + fond de valise ; intro et fin = texte sur la chambre floutée |
| Chat | 3 + saut | 2 | Dans la chambre + couché sur 2 cases ; la pose 1 case réutilise la pose couchée |
| Interface | 14 | 6 | Gadget IA + 5 pictos ; chrono, score, to-do, bulle et boutons faits en code |
| **Total** | **≈ 57** | **≈ 28** | |

Le seul gros morceau reste le décor de la chambre : c'est lui qu'il faut commencer en premier.

## Ce qui ne se dessine pas

- **Fait en code** : l'assombrissement des couches (75 % puis 55 % de luminosité), le contour vert ou rouge pendant le glisser, la bordure rouge d'une contrainte violée.
- **Hors de cette version** : les étapes Lune et Mars, les menus, la sauvegarde.
- **Sons, si on en ajoute** : prendre un objet, le poser, un refus, le miaulement du chat, l'alarme du chrono, la valise qui se ferme.
