---
title: "La parallaxe : mesurer la distance des étoiles avec son pouce"
date: 2026-12-02
tags:
  - digest/physique
  - physique/astronomie
  - physique/optique
numero: "[[Le Digest/2026-12-02]]"
---

Tends le bras, lève le pouce, et regarde-le en fermant un œil, puis l'autre. Ton pouce semble **sauter** par rapport au décor. C'est la **parallaxe** : un objet proche semble se déplacer quand on change de point de vue, et d'autant plus qu'il est proche. Approche ton pouce de ton visage : il saute davantage.

Les astronomes font la même chose avec les étoiles, en se servant de l'orbite de la Terre comme « deux yeux ». À six mois d'intervalle, la Terre est de part et d'autre du Soleil, à 300 millions de kilomètres de distance. Une étoile proche semble alors se déplacer très légèrement par rapport aux étoiles lointaines. En mesurant cet angle, la géométrie donne directement sa **distance**, sans aucune hypothèse sur l'étoile. Les astronomes ont même une unité pour ça : le **parsec**, la distance d'une étoile dont la parallaxe vaut une seconde d'arc, environ 3,26 années-lumière.

Le problème, c'est que ces angles sont minuscules. Même l'étoile la plus proche, Proxima du Centaure, a une parallaxe de moins d'une seconde d'arc. Le satellite **Gaia** mesure des angles d'environ **7 millionièmes de seconde d'arc** : c'est l'angle sous lequel on verrait une pièce d'un euro posée à près de 700 000 km, presque deux fois la distance de la Lune.

> [!example] À tester
> Pouce tendu, alterne les yeux et note de combien ton pouce « saute » sur un mur lointain. Mesure la distance entre tes yeux (environ 6 cm) et celle de ton bras : avec un peu de géométrie (triangles semblables), tu peux estimer la distance du mur.

> [!warning] Prudence
> Calculs vérifiés en Python : 1 parsec ≈ 3,26 années-lumière ; Proxima (parallaxe ≈ 0,77″) ≈ 1,30 pc ≈ 4,24 années-lumière ; pièce de 23,25 mm vue sous 7 µas ≈ 685 000 km. La précision de Gaia vient de Wikipédia ; la parallaxe de Proxima est de mes connaissances générales.

**Sources :** [Wikipédia (Gaia)](https://en.wikipedia.org/wiki/Gaia_(spacecraft)) · calcul personnel
