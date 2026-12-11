---
tags:
  - creation/valise-2100
---
# Valise 2100 — Spec technique (Unity)

*Version 2 du 10 novembre 2026 · Sophie. Intègre les retours de Megumin : rotation à la molette, couches assombries au lieu d'onglets, écran 2/3 – 1/3, to-do réduite aux prioritaires, chambre vue à la première personne, pliage retiré.*

## En bref

À construire : une manche jouable de l'étape 1 (chambre sur Terre). Le joueur prend des objets dans une salle et les range dans une valise en grille, sur 3 couches, avant la fin du chrono.

- **Référence de comportement** : le prototype jouable (https://claude.ai/artifact/QeK4oqJxkps5CqTVwtFMzV). Il date d'avant ces retours : quand il diffère de cette spec, **la spec fait foi**.
- **Contexte du concept** : 01-concept.md.
- Les valeurs chiffrées (durée, points, taille de grille) sont des réglages de départ, à exposer dans l'éditeur.

## États du jeu

Trois états : **Intro → Play → End**, puis « Rejouer » repart sur Play avec un état remis à zéro.

1. **Intro** : écran de règles, bouton « Commencer ».
2. **Play** : le chrono tourne. Boucle : prendre un objet → le tourner à la molette → le poser dans la valise → contrôle des contraintes.
3. **End** : déclenché par chrono à 0 ou bouton « Fermer la valise ». Affiche le détail du score.

## Valise : grille et règles

Grille de **4 colonnes × 4 lignes**, empilable sur **3 couches** = 48 cases. **Une seule vue, du dessus, sans onglets de couches.**

**Hauteur d'une case** = nombre d'objets empilés dessus (0 à 3). On ne voit que l'objet du dessus. **Plus il est profond, plus il est sombre.**

**Poser un objet** (relâcher le glisser au-dessus de la valise) : il se pose au sommet de la pile, à condition que

1. toutes ses cases soient dans la grille ;
2. toutes ses cases soient à la même hauteur (sinon : « pas dans le vide », il faut un appui sous chaque case) ;
3. cette hauteur soit inférieure à 3.

L'objet prend la couche = hauteur + 1. Conséquence : on ne peut jamais glisser un objet sous un autre.

**Point d'ancrage** : la case sous le curseur = coin haut-gauche de la boîte englobante de la forme.

**Reprendre un objet posé** : le glisser depuis la valise, seulement s'il est au sommet sur toutes ses cases. Pour atteindre un objet profond, il faut d'abord retirer ce qu'il y a dessus. Un objet lâché hors de la valise retourne dans la chambre.

| Case | Rendu |
|---|---|
| Objet visible en couche 3 (dessus) | Couleur pleine |
| Objet visible en couche 2 | Couleur assombrie (point de départ : 75 % de luminosité, à régler) |
| Objet visible en couche 1 (fond) | Couleur très assombrie (point de départ : 55 %) |
| Objet en violation de contrainte | Bordure rouge |
| Vide | Fond de la valise |
| Aperçu pendant le glisser | Forme révélée ; contour vert si posable, rouge sinon |

Si l'assombrissement ne suffit pas en test, ajouter un petit indicateur de hauteur (points) sur chaque case.

## Objets

18 objets, **48 cases au total = exactement la valise** : une valise pleine sans trou est possible. Chaque objet a **une forme fixe**, qu'on tourne à la molette (le pliage du prototype est retiré).

| Objet | Liste | Points | Forme (cases) | Propriétés |
|---|---|---|---|---|
| Combinaison spatiale | Prioritaire | 100 | Rectangle 2×3 (6) | Lourd |
| Vêtements | Prioritaire | 100 | L (4) | — |
| Gadget IA | Prioritaire | 100 | Carré 2×2 (4) | Électronique, rien dessus |
| Téléphone | Prioritaire | 100 | 1 case | Électronique |
| Album photo | Prioritaire | 100 | 1×2 (2) | Fragile |
| Passeport | Prioritaire | 100 | 1 case | Rien dessus |
| Chaussures | Bonus | 100 | Carré 2×2 (4) | Lourd |
| Pull | Bonus | 100 | Ligne de 3 (3) | — |
| Oreiller de voyage | Bonus | 100 | Carré 2×2 (4) | — |
| Lettre manuscrite | Bonus | 300 | 1 case | — |
| Doudou | Bonus | 150 | Petit L (3) | — |
| Bocal de terre | Bonus | 200 | 1 case | Fragile |
| Gourde | Bonus | 100 | 2×1 (2) | Liquide |
| Croquettes du chat | Bonus | 100 | T (4) | Lourd |
| Livre papier | Bonus | 100 | 2×1 (2) | Lourd |
| Casque audio | Bonus | 100 | Petit L (3) | Électronique |
| Chargeur | Bonus | 100 | 1 case | Électronique |
| Trousse de toilette | Bonus | 100 | 1×2 (2) | Liquide |

- **Rotation (molette)** : par quarts de tour. Ne garder que les orientations distinctes ; sur une forme symétrique (carré, 1 case), la molette ne change rien.
- **Forme cachée** : dans la chambre, l'objet ne montre pas sa forme. Elle se révèle quand on le glisse au-dessus de la valise.
- **Pièges « changement de forme »** : idée de Megumin (un objet qui change de forme tout seul), à définir. Voir les questions ouvertes.

## Contraintes, chat, chrono, score

Les contraintes ne bloquent pas la pose : elles sont recalculées après chaque action, signalées en rouge et par le gadget IA, puis pénalisées au score.

| Contrainte | Violation si… |
|---|---|
| Rien dessus | Un objet occupe une case au-dessus d'une de ses cases, sur n'importe quelle couche supérieure |
| Fragile | Un objet **lourd** est au-dessus d'une de ses cases, sur n'importe quelle couche supérieure |
| Liquide | Un objet **électronique** est voisin (haut, bas, gauche, droite sur la même couche) ou juste au-dessus ou en dessous (couche ±1) |

**Le chat** : après 20 s, puis toutes les 18 s s'il n'est pas déjà dans la valise. Il saute au sommet de la pile, sur 2 cases horizontales voisines de même hauteur (sinon 1 case, sinon rien). Il bloque ces cases comme un objet. Un clic le déloge.

**Chrono** : 120 s par défaut (réglable). Passe en rouge sous 15 s.

**Score en cours** = points des objets rangés − 150 par violation.

**Score final** :

| Ligne | Calcul |
|---|---|
| Objets rangés | Somme des points des objets dans la valise |
| Remplissage | % de cases remplies × 2, ou +500 si les 48 cases sont pleines |
| Contraintes | −150 par violation |
| Prioritaires oubliés | −200 par objet prioritaire absent |
| Chat | −100 s'il est encore dans la valise |
| Temps restant | +3 par seconde si la valise est fermée avant la fin |

Exemple vérifié dans le prototype : 3 objets rangés (+300), 10 cases sur 48 = 21 % (+42), 1 violation (−150), 4 prioritaires oubliés (−800), 120 s restantes (+360) → **−248**.

## Écran et contrôles

Un seul écran plein, deux zones visibles en même temps : **la chambre sur 2/3 à gauche, la valise sur 1/3 à droite** (en 1280×800 : environ 853 px et 427 px). Objectif : compris au premier coup d'œil, peu d'informations à l'écran.

- **Chambre** : vue à la première personne, point de vue fixe (on est dans les yeux du personnage). Les objets sont posés sur le lit et les meubles, on les prend au curseur. **Chrono et score dans un coin de la chambre.**
- **To-do list** : seulement les objets prioritaires. Les bonus ne sont pas listés et leurs points ne sont pas affichés : on les voit au score.
- **Valise** : la grille vue de dessus, sans boutons.
- **Messages** (refus, contrainte, chat) : courts, en surimpression près de la valise.

| Action | Commande |
|---|---|
| Prendre, poser, reprendre un objet | Clic gauche maintenu (glisser-déposer) |
| Tourner l'objet tenu | Molette de la souris |
| Remettre un objet dans la chambre | Le lâcher hors de la valise |
| Déloger le chat | Clic sur le chat |
| Fermer la valise avant la fin | À définir (bouton discret, ou fin au chrono uniquement) |

## Architecture Unity suggérée

Une proposition pour démarrer, à adapter librement.

| Élément | Rôle |
|---|---|
| `ItemDefinition` (ScriptableObject) | Nom, nom court, couleur, points, prioritaire, forme (`Vector2Int[]`), drapeaux lourd / fragile / liquide / électronique / rien dessus, sprite |
| `LevelDefinition` (ScriptableObject) | Taille de grille, nombre de couches, durée, liste des objets, délais du chat |
| `SuitcaseGrid` (C# pur) | Tableau `[couche, ligne, colonne]` d'identifiants, `CanPlace`, `Place`, `CanRemove`, `Remove`. Sans dépendance à l'UI : testable en tests unitaires |
| `ConstraintChecker` (C# pur) | Renvoie la liste des violations à partir de la grille |
| `ScoreCalculator` (C# pur) | Score en cours et détail final |
| `HeldItem` | Objet en main et index de rotation (molette) |
| `GameManager` | Machine à états Intro / Play / End, chrono, apparition du chat |
| Vues UI | Salle, grille de la couche active, panneau « En main », to-do, bulle. Elles lisent l'état et ne contiennent aucune règle |

- **Rotations** : précalculer les orientations distinctes de chaque forme ((l, c) → (c, −l), puis ramener au coin haut-gauche).
- **Glisser-déposer** : avec uGUI, les interfaces `IBeginDragHandler`, `IDragHandler`, `IDropHandler` et `IPointerEnterHandler` de `UnityEngine.EventSystems` suffisent.
- **Tests prioritaires** : gravité, rien sous un objet, retrait bloqué, chaque contrainte, total à 48 cases.
- **Molette** : `IScrollHandler` de `UnityEngine.EventSystems`, ou la molette via l'Input System.
- **Assombrissement par couche** : teinte du sprite (ou `Image.color`) multipliée selon la hauteur de la case.

## Hors périmètre et questions ouvertes

**Pas dans cette version** : étapes Lune et Mars, sons, sauvegarde, menus, graphismes finaux (la DA est dans le récap).

- [ ] Valise 100 % pleine : condition de victoire, ou bonus comme aujourd'hui ?
- [ ] 3 couches de 4×4 : on garde, ou 4 à 5 couches comme évoqué ?
- [ ] Pièges « changement de forme » : quels objets, quand, comment le joueur est prévenu ?
- [ ] Autres conditions spéciales évoquées (« pas au fond », « pas à côté de… ») : lesquelles garder ?
- [ ] Les contraintes doivent-elles bloquer la pose au lieu de pénaliser ?
- [ ] Prioritaire manquant en fin de chrono : défaite, ou pénalité comme aujourd'hui ?
- [ ] Chambre semi-procédurale avec des bouts de lore : pour plus tard ?
