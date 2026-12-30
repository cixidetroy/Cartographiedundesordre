---
title: "Chez Nvidia, un petit modèle d'IA qui repasse plusieurs fois dans ses propres couches pour mieux réfléchir"
date: 2026-12-29
tags:
  - digest/tech-ia
numero: "[[Le Digest/2026-12-29]]"
---

Le 22 décembre, la branche recherche de Nvidia a publié Dory 2.0, un modèle de langage de 4 milliards de paramètres. C'est un petit modèle, qui peut tourner sur un ordinateur puissant, et ses poids sont ouverts : on peut le télécharger et l'utiliser, y compris pour un usage commercial. Sa particularité : à chaque question, on choisit combien de fois il « réfléchit », de une à quatre boucles.

Comment ça marche ? Un modèle de langage est une pile de couches de calcul que chaque mot traverse une fois. Dory 2.0 a 52 couches, en trois blocs : 14 à l'entrée, 24 au milieu, 14 à la sortie. Le bloc du milieu peut être parcouru jusqu'à quatre fois de suite, avec les mêmes réglages à chaque passage : plus de calcul, mais pas un paramètre de plus. Pour l'entraîner, l'équipe a aussi fait du modèle son propre professeur : la version à quatre boucles apprend à la version à une boucle à mieux répondre.

Résultats annoncés : à une boucle, 74,8 % de réussite à l'AIME 2025, un concours de mathématiques ; à quatre boucles, 94,6 %. Pour corriger de vrais bugs de logiciels (le test SWE-bench Verified), on passe de 47,1 % à 65,5 %. Le modèle écrit aussi des réponses plus courtes quand il boucle davantage. Les limites : chaque boucle coûte du calcul, l'essentiel du gain vient de la deuxième, et l'auto-apprentissage, fait sur des maths et du code, a légèrement fait baisser quelques scores. Nvidia conseille deux boucles par défaut.

**En bref :** la société française Mistral AI confirme un « incident de sécurité » survenu en novembre : des intrus ont eu accès à un petit nombre de ses environnements de test ; les identifiants volés ont été révoqués et les clients prévenus, sans précision sur les données touchées ni sur l'origine de l'attaque.

> [!warning] Prudence
> tous les scores de Dory 2.0 viennent de Nvidia, avec une seule mesure par test, sans vérification indépendante pour l'instant. L'incident de Mistral AI ne m'est connu que par une revue de presse, que je n'ai pas pu recouper avec une seconde source.

**Sources :** Nvidia Research (page « Dory2.0 4B », 22 décembre), AI Wiki (« Dory 2.0 ») ; bulletin Ecolin (28 décembre)
