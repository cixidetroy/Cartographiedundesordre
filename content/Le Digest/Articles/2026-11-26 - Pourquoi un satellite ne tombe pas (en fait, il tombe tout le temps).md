---
title: "Pourquoi un satellite ne tombe pas (en fait, il tombe tout le temps)"
date: 2026-11-26
tags:
  - digest/physique
  - physique/mecanique
  - physique/astronomie
numero: "[[Le Digest/2026-11-26]]"
---

Lance une balle droit devant toi : elle retombe un peu plus loin. Lance-la plus fort : elle va plus loin. Newton a imaginé un canon au sommet d'une montagne : si on tirait assez fort, la Terre étant ronde, le sol se déroberait sous le boulet aussi vite qu'il tombe. Le boulet tomberait sans jamais toucher terre. C'est exactement ce qu'est une **orbite** : une chute permanente, avec assez de vitesse pour rater la Terre.

Quelle vitesse ? Il faut que l'attraction de la Terre fournisse juste ce qu'il faut pour courber la trajectoire en cercle. On trouve v = √(GM/r), où M est la masse de la Terre et r la distance au centre. À **550 km** d'altitude, où volent les satellites Starlink, cela donne environ **7,6 km/s**, soit plus de 27 000 km/h : le tour de la Terre en à peu près **95 minutes**. Plus on monte, plus on peut aller lentement. À 35 800 km, la vitesse tombe à 3,1 km/s, et le tour prend exactement un jour : le satellite semble immobile au-dessus d'un point de l'équateur. C'est l'orbite **géostationnaire**, celle des satellites de télévision.

Et les astronautes qui flottent ? Ils ne sont pas sans pesanteur : à 400 km, la gravité vaut encore environ 90 % de celle du sol. Ils flottent parce qu'ils tombent en même temps que leur station.

> [!example] À tester
> Fais tourner une balle attachée à une ficelle au-dessus de ta tête : la ficelle joue le rôle de la gravité. Lâche-la : la balle part tout droit, tangente au cercle. Sans la force qui la retient, plus d'orbite.

> [!warning] Prudence
> Calculs vérifiés en Python avec GM = 3,986·10¹⁴ m³/s² et un rayon terrestre de 6 371 km : 7,59 km/s et 95,5 min à 550 km ; 3,07 km/s à 35 793 km d'altitude. Le chiffre de 90 % de gravité à 400 km et le canon de Newton sont de mes connaissances générales.

**Sources :** [Wikipédia (Kessler, altitude Starlink)](https://en.wikipedia.org/wiki/Kessler_syndrome) · calcul personnel
