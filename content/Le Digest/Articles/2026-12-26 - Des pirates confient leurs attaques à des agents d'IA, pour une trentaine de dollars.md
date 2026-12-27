---
title: "Des pirates confient leurs attaques à des agents d'IA, pour une trentaine de dollars"
date: 2026-12-26
tags:
  - digest/tech-ia
numero: "[[Le Digest/2026-12-26]]"
---

Microsoft a publié le 23 décembre un rapport rare : ses chercheurs ont pu lire les « conversations » entre des pirates et leurs agents d'IA. Ils ont trouvé sur Internet des centaines de serveurs mal protégés, appartenant aux attaquants eux-mêmes. Ces serveurs faisaient tourner des logiciels d'attaque automatisée, et en gardaient tout l'historique.

Un cas résume la méthode. Sur une de ces installations, un agent « chef » distribuait le travail à quatorze agents « ouvriers ». En moins de cinq jours, l'ensemble a visé 25 adresses de serveurs d'établissements financiers. Il a fait plus de 17 000 appels à des modèles d'IA, soit près de 1,6 milliard de « tokens », les morceaux de texte que lit et écrit un modèle. Coût estimé : environ 30 dollars. Le truc des pirates : des modèles bon marché, et un contexte mis en cache, réutilisé d'un appel à l'autre au lieu d'être relu en entier, ce qui coûte bien moins cher. Les agents n'étaient pas infaillibles : l'un d'eux a inventé des soldes de comptes.

Le même jour, Cloudflare, qui protège une grande partie des sites web, disait avoir reçu 3 000 % d'appels en plus à son équipe d'urgence depuis le 1er décembre. Selon l'entreprise, les attaques pilotées par IA s'en prennent d'abord aux serveurs de test et de développement, moins surveillés. Les deux recommandent la même chose : protéger ces serveurs comme les autres, et repérer vite les comportements anormaux, comme un téléchargement massif de fiches clients. Rien ne prouve, en revanche, que l'attaque contre les 25 cibles financières ait réussi.

**En bref :** à Wall Street, l'action Xerox a plus que doublé en quelques séances, et Kodak a pris environ 43 % en deux semaines après avoir relancé le microfilm : des petits porteurs parient que la peur des cyberattaques fera revenir les archives papier, alors que les comptes de Xerox restent mauvais. La compagnie Iberia prévient des clients qu'un pirate a accédé à son système de bagages perdus (noms, coordonnées, numéros de billet, adresse de livraison des valises).

> [!warning] Prudence
> les chiffres viennent de Microsoft et de Cloudflare eux-mêmes. Cloudflare ne donne pas le nombre d'appels de départ, donc les 3 000 % ne disent rien du volume réel. Le nombre de victimes d'Iberia n'est pas publié, et l'information ne vient que d'Euronews.

**Sources :** Microsoft Security Research (23 décembre), résumé de Brandefense (24 décembre) ; TechCrunch (23 décembre) ; Reuters via The Galveston County Daily News (23 décembre) ; Euronews (25 décembre)
