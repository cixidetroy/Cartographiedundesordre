---
title: "Pourquoi les virages d'autoroute ne sont pas de simples arcs de cercle"
date: 2026-12-18
tags:
  - digest/physique
numero: "[[Le Digest/2026-12-18]]"
---

Sur une autoroute, une ligne droite ne débouche jamais directement sur un virage en arc de cercle. Entre les deux, les ingénieurs placent une courbe de raccordement dont la courbure augmente peu à peu : la clothoïde, ou spirale de Cornu. On ne la voit pas sur la carte, mais on la sent dans la voiture. Elle sert aussi sur les voies ferrées, et même dans les sabots des pylônes de téléphériques.

La raison est cinématique. Dans le repère de Frenet, l'accélération d'une voiture se décompose en deux parties : une partie le long de la trajectoire, dv/dt, et une partie normale, dirigée vers le centre du virage, qui vaut v²/R, où R est le rayon de courbure. En ligne droite, R est infini et l'accélération normale est nulle. Dans un virage de 250 m de rayon pris à 90 km/h, soit 25 m/s, elle vaut environ 2,5 m/s², le quart de g. Si la droite touchait directement le cercle, cette accélération passerait de zéro à 2,5 m/s² en un instant : un à-coup pour les passagers, et un coup de volant brutal pour le conducteur.

La clothoïde règle ce problème : sa courbure, 1/R, est proportionnelle à la distance parcourue depuis la ligne droite. À vitesse constante, l'accélération normale monte donc régulièrement, sans saut. C'est aussi la trajectoire que trace une voiture qui roule à vitesse constante pendant que le conducteur tourne le volant à vitesse constante. L'ingénieur américain Arthur Talbot l'a appliquée aux chemins de fer à la fin du XIXe siècle ; Euler, puis Augustin Fresnel et Alfred Cornu l'avaient étudiée bien avant, Fresnel et Cornu à propos de la diffraction de la lumière.

> [!info] Côté cours
> Phys. Ch.15 · Cinématique du point. Parties concernées : Cours III · Coordonnées polaires et mouvement circulaire ; Cours IV · Trajectoire connue : le repère de Frenet. Loi en jeu : dans la base de Frenet, a = (dv/dt) T + (v²/R) N ; l'accélération normale v²/R dépend de la courbure de la trajectoire, même quand la vitesse ne change pas.

**Pour l'oral :** accroche : « Un virage peut-il être trop bien dessiné ? » Expérience : un smartphone avec une application d'accéléromètre posé dans une voiture, ou sur un chariot guidé le long d'un raccord droite-cercle tracé au sol : on compare la montée de l'accélération latérale avec et sans courbe de raccordement.

> [!warning] Prudence
> l'exemple chiffré (250 m, 90 km/h) est un ordre de grandeur de mon choix, pas une norme routière. Les sources ne s'accordent pas sur la date des travaux de Talbot (vers 1880 ou 1890). L'expérience au smartphone n'a pas été testée.

**Sources :** Wikipédia (« Clothoïde », français ; « Euler spiral », anglais), cours de Sophie (Phys. Ch.15)
