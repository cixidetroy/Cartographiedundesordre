---
title: "IBM remplace des pièces des IA par des « fractions continues » pour les rendre plus légères"
date: 2026-12-07
tags:
  - digest/tech-ia
numero: "[[Le Digest/2026-12-07]]"
---

Vendredi 4 décembre, IBM Research a publié en accès libre le code de CoFrNets, de nouvelles couches pour les réseaux de neurones. L'idée : remplacer certaines pièces des modèles de langage (les « transformers », l'architecture des IA de type ChatGPT) par un objet mathématique très ancien, la fraction continue. Selon IBM, ses modèles font aussi bien ou mieux avec 30 à 50 % de paramètres en moins. Les travaux doivent être présentés cette semaine au grand congrès d'IA NeurIPS.

Une fraction continue, c'est une division dans une division dans une division : w₀x + 1/(w₁x + 1/(w₂x + …)). IBM parle d'une « échelle » : à chaque barreau, on multiplie l'entrée par des coefficients et on ajoute l'inverse du barreau suivant. Ce genre de formule décrit des fonctions très compliquées avec peu de coefficients. IBM s'en sert surtout à la place des couches dites « feed-forward », qui mélangent les informations et contiennent une grande partie des paramètres d'un modèle ; certaines versions remplacent aussi l'attention. Le piège : les divisions sont lentes sur les puces, et elles s'emballent quand un dénominateur approche de zéro. L'équipe a réécrit le calcul pour n'avoir qu'une seule division par échelle, ce qui rend l'entraînement stable.

Moins de paramètres, ce sont des modèles moins chers à entraîner et à faire tourner. Mais les tests portent sur de petits modèles, comme GPT-2 (1,5 milliard de paramètres) ou une version réduite de Llama 3.2, loin des modèles géants d'aujourd'hui. Sur Llama, IBM parle d'ailleurs de résultats « compétitifs », pas meilleurs. L'entreprise le reconnaît elle-même : il reste à vérifier que les économies tiennent sur de grands modèles.

**En bref :** TSMC, le premier fabricant mondial de puces, a lancé jeudi en Arizona la construction de sa cinquième usine et annonce 100 milliards de dollars d'investissement de plus aux États-Unis. En Australie, la chaîne de supermarchés Woolworths indique qu'une base de données piratée contient des informations sur jusqu'à 14 millions de clients (noms, dates de naissance, adresses), sans données bancaires ni mots de passe.

> [!warning] Prudence
> Les gains de 30 à 50 % sont annoncés par IBM, sans vérification indépendante ; le billet d'IBM sur la version « générative » porte une date ambiguë. Pour TSMC, le total investi aux États-Unis serait de 265 milliards selon l'entreprise, 365 selon Donald Trump sur scène. Les chiffres de Woolworths viennent de l'entreprise et sont encore en cours d'évaluation.

**Sources :** The Next Web (4 décembre), IBM Research (blog CoFrGeNet) ; Best Productivity Resources et AIE News (revues de presse du 5 décembre)
