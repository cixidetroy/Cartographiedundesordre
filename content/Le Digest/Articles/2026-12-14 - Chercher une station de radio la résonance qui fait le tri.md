---
title: "Chercher une station de radio : la résonance qui fait le tri"
date: 2026-12-14
tags:
  - digest/physique
numero: "[[Le Digest/2026-12-14]]"
---

Autour de toi, en ce moment, des dizaines de stations de radio émettent en même temps. L'antenne d'un poste les capte toutes à la fois : elle reçoit un mélange de signaux, chacun « porté » par une fréquence différente. Quand tu tournes le bouton, tu ne vas pas chercher la station plus loin : tu demandes au poste de n'en écouter qu'une.

Le tri se fait par résonance. Dans les premiers étages du poste, un circuit associe une bobine et un condensateur, avec un peu de résistance : un circuit RLC. Soumis à toutes ces fréquences à la fois, il ne réagit fortement qu'à une seule, sa fréquence de résonance, fixée par la bobine et le condensateur. Le courant y est grand pour cette fréquence et presque nul pour les autres. Le bouton de réglage fait varier la capacité du condensateur (ou l'inductance de la bobine), donc déplace ce pic de résonance d'une station à l'autre.

Encore faut-il que le pic soit assez fin pour ne laisser passer qu'une station. C'est le rôle du facteur de qualité : plus la résistance est faible, plus la résonance est aiguë, et plus la bande de fréquences qui passe est étroite. En ondes moyennes, autour de 1 MHz, deux stations voisines ne sont séparées que de quelques kilohertz : il faut une bande passante de cet ordre, donc un facteur de qualité de l'ordre de la centaine. Les premiers postes à galène, au circuit trop amorti, laissaient souvent entendre deux stations à la fois.

> [!info] Côté cours
> Phys. Ch.8 · Régime sinusoïdal – Résonance. Parties concernées : Cours IV · La résonance en intensité et Cours V · Facteur de qualité et acuité. Loi en jeu : dans un RLC série en régime sinusoïdal forcé, l'amplitude du courant est maximale à f0 = 1/(2π√(LC)), quelle que soit R ; la bande passante vaut Δf = f0/Q, avec Q d'autant plus grand que R est petite.

**Pour l'oral :** accroche : « Comment un poste choisit-il une station parmi toutes celles que reçoit son antenne ? » Expérience : un RLC série alimenté par un GBF ; tracer la tension aux bornes de R en fonction de la fréquence pour deux résistances, et montrer que le pic reste au même endroit mais s'élargit quand R augmente.

> [!warning] Prudence
> les postes modernes sont pour la plupart des « superhétérodynes » ou numériques : le tri ne repose plus sur un seul circuit accordé, mais le principe de la résonance reste à l'entrée et dans les étages de filtrage. L'écart de 9 kHz entre stations en ondes moyennes en Europe et la valeur du facteur de qualité sont des ordres de grandeur de mes connaissances générales, pas des sources lues.

**Sources :** Wikipédia (« LC circuit » et « Crystal radio », anglais)
