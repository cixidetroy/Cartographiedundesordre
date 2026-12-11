---
title: "Pourquoi le vent rend-il le froid plus « froid » ?"
date: 2026-12-03
tags:
  - digest/physique
  - physique/thermo
numero: "[[Le Digest/2026-12-03]]"
---

L'épisode de froid qui s'installe sur la France doit durer jusqu'à la mi-décembre, et les bulletins météo parlent de « température ressentie ». Pourtant, le vent ne fait pas baisser la température de l'air : un thermomètre exposé au vent affiche la même valeur qu'à l'abri. Alors que se passe-t-il ?

Notre corps est chaud, et il réchauffe en permanence une fine couche d'air collée à la peau. Cette couche tiède agit comme un **isolant**. Quand le vent souffle, il l'arrache sans cesse et la remplace par de l'air froid : la peau perd sa chaleur beaucoup plus vite. C'est de la **convection**, le même principe que lorsqu'on souffle sur une soupe pour la refroidir. Ce que nous sentons, ce n'est pas la température, c'est la **vitesse à laquelle nous perdons de la chaleur**.

La « température ressentie » traduit cette perte de chaleur en un chiffre parlant : c'est la température qu'il faudrait, sans vent, pour avoir aussi froid. Avec la formule utilisée par plusieurs services météo, 0 °C et un vent de 20 km/h donnent environ −5 °C ressentis ; −5 °C et 60 km/h, environ −16 °C.

> [!example] À tester
> Mouille le dos de tes deux mains. Laisse l'une au repos et souffle doucement sur l'autre, ou passe-la devant un ventilateur : elle refroidit bien plus vite. Un thermomètre de cuisine posé devant le ventilateur, lui, ne bougera presque pas (sauf s'il est mouillé : l'évaporation le refroidit, c'est un autre effet).

> [!warning] Prudence
> Calculs vérifiés en Python avec la formule de l'Institut royal météorologique de Belgique (0 °C et 20 km/h : −5,2 °C ; −5 °C et 60 km/h : −15,7 °C). Futura-Sciences donne des valeurs proches mais pas identiques (−10 °C pour −5 °C et 20 km/h, quand la formule donne −11,6 °C) : plusieurs formules existent, et la notion est contestée par une partie des scientifiques.

**Sources :** [IRM Belgique](https://www.meteo.be/fr/infos/dico-meteo/temperature-sensible) · [Europe 1 (d'après Météo-France)](https://www.europe1.fr/societe/meteo-comment-calcule-t-on-les-temperatures-ressenties-alors-que-le-froid-sinstalle-en-france-4223967) · [Futura-Sciences](https://www.futura-sciences.com/planete/questions-reponses/meteorologie-t-on-plus-froid-il-y-vent-13307/) · [Environnement Canada](https://www.canada.ca/fr/services/environnement/meteo/conditionsdangereuses/indice-refroidissement-eolien.html)
