---
tags:
  - creation/valise-2100
---
# Valise 2100 — Récap concept

*Version 1 du 9 novembre 2026 · Sophie · Idée originale : Megumin. Pour les règles du jeu, la spec Unity (02-spec-unity.md, version 2) fait foi : elle a remplacé plusieurs points de ce récap (voir l'encadré à la fin).*

## Pitch

Un puzzle arcade chronométré : on fait sa valise en drag & drop, avec des objets aux formes « à la Tetris » et des contraintes pièges.

**Histoire** : en 2100, une jeune fille quitte Metroland, sa ville natale. Elle rejoint sa famille, partie un mois plus tôt, à la station lunaire E221, puis tous partent s'installer sur Mars. Elle est la dernière de la famille encore sur Terre.

## Gameplay

- **Deux écrans visibles en même temps** (haut/bas façon DS, ou gauche/droite) : la salle et la valise.
- **Salle** : tous les objets sont visibles. Ce n'est pas un cherche-et-trouve.
- **Drag & drop** : on attrape un objet dans la salle et on le lâche dans la valise. Sa vraie forme n'apparaît que dans la valise.
- **Valise en couches** (3 à 5) : on empile. Pour modifier le fond, il faut retirer ce qu'il y a au-dessus.
- **To-do list par partie** : des objets prioritaires (obligatoires, avec contraintes) et des objets secondaires (bonus de score).
- **Contraintes pièges** : l'objet change de forme, ne va pas au fond, ne doit pas être à côté de tel autre objet…
- **Rythme arcade** : un temps court.

## Boucle de gameplay

Prendre un objet → le tourner → le poser dans la valise → contrôle des contraintes, et on recommence jusqu'au chrono. Le score ouvre l'étape suivante.

## Étapes (proposition)

Un voyage = une étape = une salle. On commence par la Terre ; les deux autres viendront si on a le temps.

| Étape | Salle | Ce qui change |
|---|---|---|
| 1. Terre | Sa chambre à Metroland | Tutoriel, peu de contraintes, beaucoup de souvenirs |
| 2. Lune | Une cabine de la station E221 | Faible gravité : les objets flottent ou glissent ? |
| 3. Mars | L'embarquement final | Valise plus petite, règles strictes (douane spatiale) |

## Objets et contraintes (première liste)

| Objet | Type | Contrainte / rôle |
|---|---|---|
| Gadget IA | Prioritaire | Toujours en haut. Il parle (indices) |
| Passeport spatial | Prioritaire | En haut, pour le contrôle |
| Vêtements spatiaux | Prioritaire | Grosse pièce rigide |
| Vêtements habituels | Prioritaire | Souples, changent de forme : bouche-trous |
| Album photo numérique | Prioritaire | Fragile : rien de lourd dessus |
| Téléphone | Prioritaire | Petite pièce |
| Batterie / chargeur | Prioritaire | Doit être à côté du gadget |
| Kit santé / oxygène | Prioritaire (Lune, Mars) | — |
| Gourde | Secondaire | Pas à côté de l'électronique |
| Croquettes du chat | Secondaire | — |
| Bocal de terre / plante | Secondaire | Fragile, loin des liquides |
| Lettre manuscrite | Secondaire | Rare en 2100 : gros score |
| Doudou | Secondaire | Souple |
| Néon souvenir de Metroland | Secondaire | Forme biscornue |

**Le chat** n'est pas un objet à ranger : c'est un piège. Il saute dans la valise et prend de la place, il faut le déloger.

## Direction artistique (moodboard)

- **Vue** : isométrique.
- **Palette** : pastels chauds (rose, corail, orange) pour Mars, néons en pixel art pour Metroland.
- **Chambre** : isométrique et cosy, à l'écran « salle ».
- **Gadget IA** : un petit robot-compagnon rond, mignon et lumineux.
- **Décors des étapes 2 et 3** : sol lunaire, colonies en dômes, désert martien.

## Questions ouvertes (version 1)

- La valise doit-elle être 100 % pleine (condition de victoire) ou est-ce un bonus de score ?
- Combien de couches : 3, 4 ou 5 ?
- Valide-t-on les 3 étapes Terre → Lune → Mars ?
- Dans la salle, un objet a-t-il une forme trompeuse avant d'arriver dans la valise ?
- Temps écoulé avec des prioritaires manquants : défaite ou pénalité ?
- Le chat : piège, ou objet à emporter (dans sa caisse) ?

## Ce que la spec version 2 a changé

- La chambre est vue **à la première personne** (et non en isométrique) et occupe **2/3 de l'écran** ; la valise occupe le tiers droit.
- **3 couches** de 4 × 4, une seule vue du dessus, couches **assombries** selon la profondeur (pas d'onglets).
- **Rotation à la molette**, formes fixes (pas d'objets qui se plient).
- La **to-do** ne montre que les prioritaires.
- La liste d'objets est passée à **18 objets** (48 cases), avec les contraintes lourd, fragile, liquide, électronique, rien dessus.
- Le **chat** est un piège (il saute dans la valise).
