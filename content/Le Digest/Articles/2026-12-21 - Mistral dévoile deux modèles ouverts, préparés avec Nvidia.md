---
title: "Mistral dévoile deux modèles ouverts, préparés avec Nvidia"
date: 2026-12-21
tags:
  - digest/tech-ia
numero: "[[Le Digest/2026-12-21]]"
---

Jeudi 17 décembre, l'entreprise française Mistral AI a publié en préversion les deux premiers modèles de sa famille Mistral 5 : Flash et Nano. Leurs « poids », c'est-à-dire les milliards de nombres appris pendant l'entraînement, sont téléchargeables : on peut donc les faire tourner sur ses propres machines, sans passer par Mistral. Ils ont été préentraînés avec Nvidia, le fabricant de puces.

Flash compte 422 milliards de paramètres, mais n'en utilise que 24 milliards environ à chaque étape. C'est le principe du « mélange d'experts » : le modèle est découpé en spécialistes, et un aiguilleur ne réveille que ceux dont il a besoin. On garde les connaissances d'un très grand modèle, avec le coût de calcul d'un modèle bien plus petit. Nano, avec 95 milliards de paramètres dont 7 milliards actifs, tient sur une seule carte graphique professionnelle. Les deux acceptent des documents très longs, jusqu'à un million de « tokens » (des morceaux de mots).

Le cabinet Artificial Analysis donne à Flash un indice de 40, le meilleur score pour un modèle ouvert conçu hors de Chine. Deux limites : c'est une préversion, et « ouvert » ne veut pas dire « libre ». La licence impose un contrat séparé aux très grandes entreprises et à celles qui revendent le modèle comme service.

**En bref :** à l'université de Nottingham, des ingénieurs recréent l'effet tournant des anciens haut-parleurs d'orgue sans aucune pièce mobile, en faisant circuler le son dans un cercle de haut-parleurs. En Finlande, le renseignement intérieur (Supo) accuse les services russes d'essayer de prendre le contrôle de comptes Signal de fonctionnaires, avec de faux messages d'assistance ou des QR codes piégés ; le chiffrement de Signal n'est pas cassé.

> [!warning] Prudence
> une partie des performances est annoncée par Mistral. Le détail de la licence vient des notes de suivi du Digest et de la presse spécialisée, pas d'une lecture du contrat. Le Supo ne dit pas si des comptes ont réellement été pris.

**Sources :** MarkTechPost (18 décembre), Technology.org (18 décembre), INITE News (18 décembre) ; ScienceDaily (18 décembre) ; Meduza (17 décembre)
