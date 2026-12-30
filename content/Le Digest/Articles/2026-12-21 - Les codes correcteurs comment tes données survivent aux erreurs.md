---
title: "Les codes correcteurs : comment tes données survivent aux erreurs"
date: 2026-12-21
tags:
  - digest/dossier
numero: "[[Le Digest/2026-12-21]]"
---

*Un CD rayé qui joue sans un accroc, une photo envoyée depuis les confins du Système solaire, un appel passé dans un train. À chaque fois, des données arrivent abîmées, et la machine les répare toute seule. Le secret tient en une idée : ajouter un peu de redondance, mais bien choisie.*

### I. Réparer sans redemander

La méthode naïve consiste à tout répéter trois fois et à voter. Si l'on reçoit 1, 1, 0, on garde 1. Ça marche, mais on triple la longueur du message. En 1948, Claude Shannon montre qu'on peut faire bien mieux : pour chaque canal bruité, il existe une limite de débit, sa capacité, et en dessous de cette limite on peut rendre les erreurs aussi rares qu'on veut. Il prouve que de bons codes existent. Il ne dit pas comment les construire.

Richard Hamming, aux Bell Labs, a un problème plus terre à terre : sa machine à relais s'arrête à la moindre erreur, et le week-end, personne n'est là pour la relancer. Si elle sait qu'il y a une erreur, se dit-il, pourquoi ne la corrige-t-elle pas ? En 1950, il publie sa solution. Pour 4 bits utiles, il ajoute 3 bits de contrôle, chacun surveillant un groupe différent. Trois contrôles, justes ou faux, donnent huit combinaisons : une pour « tout va bien », et une pour chacune des sept positions possibles de l'erreur. La machine sait donc quel bit est faux, et l'inverse.

> [!abstract] Frise
> **1948** : Shannon établit la limite théorique. · **1950** : Hamming publie le premier code correcteur pratique. · **1960** : Reed et Solomon inventent leur code ; Gallager, les codes LDPC. · **1977** : Lancement des sondes Voyager. · **1993** : Berrou et Glavieux présentent les turbocodes. · **1996** : Les codes LDPC sont redécouverts. · **2003** : Ils entrent dans la télévision par satellite. · **Aujourd'hui** : Ils protègent les données de la 5G.

**Sources :** CIO (« 60 Years of Hamming Codes »), IEEE Technology Navigator (« Error Correction Codes »), National Academies (« From Research to Reward »)

### II. Du CD aux confins du Système solaire

Dans la vraie vie, les erreurs arrivent souvent en paquets. Une rayure sur un disque n'efface pas un bit par-ci par-là : elle en détruit des milliers à la suite. En 1960, Irving Reed et Gustave Solomon trouvent la parade : corriger des blocs de plusieurs bits plutôt que des bits isolés. Un bloc abîmé compte alors pour une seule erreur, qu'il ait perdu un bit ou tous.

Le CD ajoute une ruse, l'entrelacement : avant la gravure, on mélange l'ordre des données. Une rayure détruit donc des morceaux qui, une fois remis en ordre, viennent d'endroits différents. Chaque passage n'a que de petites blessures, faciles à soigner. Le CD peut ainsi rattraper environ 4 000 bits perdus d'affilée, à peu près 2,5 mm de piste. Les mêmes codes protègent les QR codes, qui restent lisibles même un peu salis, et les messages des sondes spatiales.

> [!warning] Prudence
> la capacité de correction du CD (4 000 bits, 2,5 mm) vient des notes de suivi du Digest et n'a pas été revérifiée.

**Sources :** IEEE Technology Navigator (« Error Correction »), Stéphane Le Goff (université de Newcastle, cours sur les codes en blocs)

### III. Deux idées venues trop tôt ou par surprise

En 1993, les spécialistes pensent que la limite de Shannon restera hors d'atteinte. Deux chercheurs travaillant en Bretagne, Claude Berrou et Alain Glavieux, annoncent qu'ils s'en approchent de très près. Leurs « turbocodes » font travailler deux décodeurs sur le même message : chacun donne son avis à l'autre, qui révise le sien, et ainsi de suite. On a comparé cela à deux personnes qui remplissent ensemble une grille de mots croisés. Ils les ont trouvés en grande partie par essais successifs ; la théorie est venue après.

Trois ans plus tard, le Britannique David MacKay redécouvre un travail oublié. En 1960, au MIT, Robert Gallager avait déjà inventé des codes aussi bons, les LDPC. Mais leur décodage demandait des milliers de petits calculateurs en parallèle : impossible à l'époque, banal sur une puce de la fin des années 1990. Aujourd'hui, les LDPC sont dans le Wi-Fi et protègent les données de la 5G.

> [!success] Verdict
> Verdict : les codes correcteurs sont la face cachée du numérique. Sans eux, ni Wi-Fi rapide ni téléphone fiable. Leur histoire dit aussi autre chose : une bonne idée peut attendre plus de trente ans la machine capable de s'en servir.

> [!warning] Prudence
> les codes de Gallager sont datés de 1960 ou de 1962 selon qu'on retient la thèse ou la publication.

**Sources :** National Academies (« From Research to Reward »), MIT News (« Gallager codes », 21 janvier 2010), IEEE Technology Navigator
