---
tags:
  - creation/valise-2100
---
# Valise 2100 — lisez-moi

*Projet de groupe pour la game jam « Voyage ». Idée originale : Megumin. Game design : Sophie. Développement (Unity) : Megumin. Mis à jour le 23 novembre 2026.*

## Le jeu en bref

Un puzzle arcade chronométré : on fait sa valise en glisser-déposer, avec des objets aux formes « à la Tetris » et des contraintes pièges.

En 2100, une jeune fille quitte Metroland, sa ville natale. Elle rejoint sa famille à la station lunaire E221, puis tous partent s'installer sur Mars. Elle est la dernière de la famille encore sur Terre.

**Une manche** (étape 1, sa chambre sur Terre) : 2 minutes pour ranger 18 objets dans une valise en grille 4 × 4 sur 3 couches (48 cases, exactement la surface des 18 objets). Les objets prioritaires de la to-do sont obligatoires ; les autres rapportent des points. Des contraintes (fragile, liquide, électronique, rien dessus) pénalisent le score, et le chat saute dans la valise pour prendre de la place.

## Les documents de ce projet

| Fichier | Contenu | Fait foi ? |
|---|---|---|
| `01-concept.md` | Le récap du concept : histoire, gameplay, étapes Terre / Lune / Mars, objets, direction artistique, questions ouvertes | Version 1 (9 nov.). Pour les règles, la spec fait foi. |
| `02-spec-unity.md` | La spec technique pour le dev : états du jeu, grille et gravité, 18 objets, contraintes, chat, chrono, score, écran, architecture Unity | **Oui** (version 2, 10 nov., avec les retours de Megumin) |
| `03-assets.md` | La liste des assets à dessiner : version complète (≈ 57) et minimum jouable (≈ 28) | Oui |

## Les liens

| Quoi | Lien |
|---|---|
| Prototype jouable (référence de comportement, antérieur à la spec v2) | https://claude.ai/artifact/QeK4oqJxkps5CqTVwtFMzV |
| Spec Unity (doc en ligne) | https://claude.ai/artifact/BwvzzTw1oqFSxPdRYCDvkE |
| Récap concept (doc en ligne) | https://claude.ai/artifact/FqkrCpuPoiU1LRvjVYpjg9 |
| Liste des assets avec schémas (doc en ligne) | https://claude.ai/artifact/JJnPnvmpyYQ52cFcSppvQ1 |
| Suivi des assets (Google Sheet, responsable et statut par asset) | https://docs.google.com/spreadsheets/d/1AzK5JsHFVLCd2-9Ksb5NnwnZpUhBLNdHBAj8P7d3Kbs/edit |

Les docs en ligne sont privés tant qu'ils ne sont pas partagés depuis leur menu Partager.

## Historique des décisions

- **9 nov.** : récap du concept, maquette et prototype jouable ; règles de gravité (on ne glisse jamais un objet sous un autre) et de rotation.
- **10 nov.** : spec Unity, puis version 2 après les retours de Megumin :
  - rotation à la molette ;
  - couches assombries au lieu d'onglets ;
  - écran 2/3 chambre, 1/3 valise ;
  - to-do réduite aux prioritaires ;
  - chambre vue à la première personne ;
  - pliage des objets retiré (c'était un ajout de Claude, pas une idée de Megumin).
- **12 nov.** : liste des assets (complète et minimum jouable).
- **13 nov.** : Google Sheet de suivi des assets.

## Ce qui reste à décider

Voir la section « Hors périmètre et questions ouvertes » de `02-spec-unity.md` : valise pleine obligatoire ou bonus, nombre de couches, pièges « changement de forme » (idée de Megumin), autres contraintes, contraintes bloquantes ou pénalités, prioritaire manquant = défaite ou pénalité, chambre semi-procédurale.

## Pour le nouveau projet Claude

- **Nom** : Valise 2100
- **Description** : Game jam « Voyage » : puzzle arcade où l'on fait sa valise en 2100. Concept, spec Unity, assets.
- **Instructions du projet** (à coller) : « On travaille sur Valise 2100, un jeu de groupe pour la game jam « Voyage ». Sophie est game designer, Megumin développe sous Unity. La spec Unity (02-spec-unity.md) fait foi pour les règles. Réponds en français. Ne commence pas une tâche avant que Sophie la valide, et vérifie toujours tes sources et tes calculs. »
