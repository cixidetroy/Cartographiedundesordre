---
title: "Le billard, DART et la quantité de mouvement"
date: 2026-11-25
tags:
  - digest/physique
  - physique/mecanique
numero: "[[Le Digest/2026-11-25]]"
---

Au billard, quand une boule en frappe une autre de plein fouet, la première s'arrête presque et la seconde part. Ce qui passe de l'une à l'autre, c'est la **quantité de mouvement** : le produit de la masse par la vitesse, p = m·v. Dans un choc, ce que perd l'une, l'autre le gagne : la quantité de mouvement totale se conserve.

DART, c'est la même chose avec des masses très différentes. La sonde pesait environ **500 kg** et filait à **6,6 km/s**. Sa quantité de mouvement : 500 × 6 600 ≈ 3,3 millions de kg·m/s. Dimorphos pèse environ 4,8 milliards de kg. Si toute cette quantité de mouvement lui était transmise, sa vitesse changerait de 3,3 millions ÷ 4,8 milliards ≈ **0,7 mm/s**. Moins d'un millimètre par seconde : c'est minuscule, mais répété sur des milliers d'orbites, ça suffit à décaler l'astéroïde de façon mesurable.

Or on a mesuré environ **2,7 mm/s**, près de quatre fois plus. Pourquoi ? Parce que le choc a projeté plus d'un million de kilos de débris dans l'espace. Ces débris partent vers l'arrière, et par réaction, ils poussent l'astéroïde vers l'avant, comme les gaz d'une fusée. Les scientifiques appellent ce bonus le facteur **β** : ici, environ 3,6. Un astéroïde fait de cailloux mal tassés éjecte beaucoup de matière, ce qui rend la déviation plus efficace.

> [!example] À tester
> Pose une boule de pétanque sur un skateboard et lance une balle de tennis dessus : le skate bouge à peine. Lance maintenant une boule de pâte à modeler qui colle, puis une balle qui rebondit fort : celle qui rebondit pousse plus, car elle repart en arrière, comme les débris de DART.

> [!warning] Prudence
> Masses et vitesses viennent de Wikipédia (masse de Dimorphos estimée, d'où une fourchette de β de 2,2 à 4,9). Calculs vérifiés en Python : 500 × 6 600 = 3,3·10⁶ kg·m/s ; 3,3·10⁶ / 4,8·10⁹ ≈ 0,69 mm/s ; × 3,6 ≈ 2,5 mm/s, proche des 2,7 mm/s mesurés. Le skateboard est une expérience de principe, non testée.

**Sources :** [Wikipédia (DART)](https://en.wikipedia.org/wiki/Double_Asteroid_Redirection_Test)
