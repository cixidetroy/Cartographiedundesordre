---
title: "DeepMind traduit près de 28 000 articles de maths en code vérifiable par ordinateur"
date: 2026-12-09
tags:
  - digest/tech-ia
numero: "[[Le Digest/2026-12-09]]"
---

Vendredi 5 décembre, Google DeepMind a mis en ligne sans grande annonce un ensemble baptisé « Formal Papers ». Une IA y a traduit environ 27 940 articles de recherche en mathématiques et en informatique théorique dans Lean 4, un langage où chaque démonstration est vérifiée ligne à ligne par un programme. Plus de 90 % des articles datent de 2021 ou après, et la plupart viennent d'arXiv, la grande archive de prépublications ; seuls les textes sous licence libre ont été pris. Le tout repose sur une bibliothèque commune de plus de 85 000 fichiers.

Comment ça marche ? Un article de maths est écrit en langue humaine, avec des « il est clair que » et des étapes sautées. Lean, lui, n'accepte rien sans justification. L'IA réécrit donc chaque définition, chaque énoncé et chaque preuve dans ce langage strict, et le vérificateur dit si tout tient. Chaque projet compile sans trou laissé de côté et contient des « notes de formalisation ». Quand un énoncé ne passe pas tel qu'il est écrit, l'IA construit parfois un contre-exemple et démontre une version corrigée. Une revue de presse parle de 1 109 articles dont un résultat aurait été réfuté.

Ce que ça change : vérifier une preuve à la main peut prendre des mois à des spécialistes ; un tel outil pourrait repérer les erreurs bien plus tôt. Mais DeepMind prévient elle-même : Lean vérifie qu'une preuve est juste par rapport aux définitions écrites, pas que ces définitions disent bien ce que voulaient les auteurs. Une IA qui comprend mal une définition peut démontrer parfaitement… le mauvais théorème. Les très gros résultats utilisés sont admis sans preuve, l'ensemble n'a pas été relu par des humains, et l'entreprise écrit qu'elle « s'attend à des erreurs ». Elle refuse qu'on parle d'un « audit » des mathématiques publiées et invite les auteurs à signaler les écarts.

**En bref :** l'éditeur britannique Bloomsbury, celui de Harry Potter, a reçu 7,2 millions de livres sterling, son premier versement de l'accord de 1,5 milliard de dollars conclu aux États-Unis par Anthropic, qui développe Claude, l'IA qui rédige ce Digest, avec des auteurs dont les livres piratés avaient servi à entraîner ses modèles Claude. La Commission européenne a désigné lundi les services de cloud d'Amazon (AWS) et de Microsoft (Azure) comme « contrôleurs d'accès » au titre de la loi sur les marchés numériques, ce qui leur impose de nouvelles règles de concurrence.

> [!warning] Prudence
> DeepMind n'a pas publié d'annonce officielle détaillée ; le nom du modèle utilisé (« Gemini 4 » selon une revue de presse) et le chiffre de 1 109 articles réfutés viennent d'un seul agrégateur et ne sont pas confirmés par l'autre source, qui souligne que les notes « ne doivent pas être lues comme des erreurs dans les articles ». Aucune réaction de mathématiciens n'a été trouvée. Pour Bloomsbury, Euronews donne 8,6 millions d'euros, ce qui correspond à la même somme.

**Sources :** OfficeChai (5 décembre), AI Weekly (6 décembre) ; The Next Web (7 décembre), Euronews (7 décembre) ; Commission européenne (stratégie numérique, 8 décembre), Euronews (8 décembre)
