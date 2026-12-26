---
title: "Google DeepMind place un « vigile » devant chaque action de ses agents d'IA"
date: 2026-12-25
tags:
  - digest/tech-ia
numero: "[[Le Digest/2026-12-25]]"
---

Un agent d'IA ne se contente plus de répondre : il lance des commandes, ouvre des liens, installe des logiciels, efface des fichiers. Le danger, c'est qu'un texte piégé, caché dans une page web ou un fichier, lui donne des ordres à l'insu de l'utilisateur. On appelle ça une injection de consignes. Le 21 décembre, Google DeepMind a présenté sa parade : un agent de sécurité qui examine chaque action d'un autre agent avant qu'elle ne s'exécute.

Le principe est mixte. La plupart des décisions sont prises par de simples règles écrites en code, très rapides : dans les tests de Google, environ deux tiers des actions n'ont pas eu besoin d'une IA. Pour les cas douteux, un modèle de langage juge l'action. Le vigile suit aussi l'origine des fichiers et des données pendant toute la session, pour repérer une attaque en plusieurs étapes, et vérifie les logiciels dans une base de code malveillant connu. Chaque action reçoit un verdict : autoriser, demander à l'utilisateur, ou refuser. Il est déjà déployé chez les développeurs de Google, et commence à l'être dans le mode automatique de l'outil Antigravity et dans l'exécution de code de l'application Gemini.

Les résultats annoncés sont encourageants, mais pas parfaits. Contre un agent attaquant, le taux d'attaques réussies passe d'environ 77 % avec un simple surveillant à base d'IA à environ 19 %. Mais les attaques découpées en plusieurs sessions réussissent encore souvent, car le vigile oublie tout quand la session redémarre. Les sabotages de projets de code réussissent encore une fois sur quatre. Côté confort, près de 99 % des actions passent sans interruption ; la vérification prend souvent moins d'une milliseconde, mais parfois plusieurs dizaines de secondes.

**En bref :** l'autorité américaine de la concurrence, la FTC, et deux États poursuivent la plateforme de jeux Roblox et son patron, accusés d'avoir trompé les parents sur la sécurité des enfants. Mistral AI lance « Mistral Discovery », une équipe de recherche scientifique avec le CNRS, l'Inria et le CERN.

> [!warning] Prudence
> tous les chiffres viennent des tests de Google lui-même, sans évaluation indépendante. Les performances de Mistral citées à l'appui de son annonce sont aussi ses propres mesures.

**Sources :** blog de Google DeepMind (21 décembre), The New Stack (22 décembre) ; AP via The Washington Times (22 décembre), s2pmag (23 décembre) ; Mistral AI, résumé de DEV Community (23 décembre)
