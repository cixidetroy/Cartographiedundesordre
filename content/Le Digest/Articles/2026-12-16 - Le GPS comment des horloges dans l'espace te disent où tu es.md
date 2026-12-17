---
title: "Le GPS : comment des horloges dans l'espace te disent où tu es"
date: 2026-12-16
tags:
  - digest/dossier
numero: "[[Le Digest/2026-12-16]]"
---

*Ton téléphone trouve ta position à quelques mètres près, sans rien envoyer : il se contente d'écouter des satellites. Derrière ce geste banal, il y a une course de la guerre froide, des horloges atomiques, et même la relativité d'Einstein.*

### I. Tout commence en écoutant Spoutnik

Octobre 1957 : l'Union soviétique lance Spoutnik, le premier satellite. Aux États-Unis, deux physiciens d'un laboratoire de l'université Johns-Hopkins, William Guier et George Weiffenbach, écoutent son « bip » radio. Comme la sirène d'une ambulance qui passe, la fréquence monte quand le satellite approche et descend quand il s'éloigne : c'est l'effet Doppler. En mesurant ce glissement, ils calculent l'orbite du satellite. Puis vient l'idée inverse : si on connaît l'orbite, on peut retrouver la position de celui qui écoute.

La Marine américaine en tire Transit, testé avec succès en 1960 : cinq satellites, une position environ toutes les heures, assez pour un sous-marin. En 1973, le ministère de la Défense lance un système plus ambitieux, Navstar GPS. Le premier satellite part en 1978. En 1983, un avion de ligne sud-coréen qui s'était égaré dans l'espace aérien soviétique est abattu ; le président Reagan annonce alors que le GPS sera ouvert aux civils. Le système est déclaré pleinement opérationnel en 1995.

> [!abstract] Frise
> **1957** : Deux physiciens calculent l'orbite de Spoutnik grâce à l'effet Doppler. · **1960** : Premier essai réussi de Transit, le système de la Marine américaine. · **1973** : Lancement du projet Navstar GPS. · **1978** : Premier satellite GPS. · **1983** : Après la destruction d'un avion de ligne, le GPS est promis aux civils. · **1995** : Le GPS est pleinement opérationnel. · **1er mai 2000** : Fin de la dégradation volontaire du signal civil. · **15 décembre 2016** : Galileo, le système européen, ouvre ses premiers services.

**Sources :** Wikipédia (« Global Positioning System », « Galileo (satellite navigation) », anglais)

### II. Mesurer une distance avec une montre

Une trentaine de satellites GPS tournent à environ 20 200 km d'altitude et font le tour de la Terre en un peu moins de 12 heures. Chacun émet en permanence un message : « je suis ici, et il est exactement telle heure ». Ton récepteur compare cette heure d'envoi à l'heure d'arrivée. La différence, multipliée par la vitesse de la lumière, donne la distance au satellite. Une erreur d'un milliardième de seconde, c'est déjà 30 cm.

Une distance place ton téléphone sur une sphère autour du satellite. Trois sphères se coupent en un point. Mais il en faut une quatrième : l'horloge de ton téléphone, bon marché, n'est pas assez précise. Le récepteur traite donc son propre décalage d'horloge comme une quatrième inconnue, et résout quatre équations avec quatre satellites. D'où les horloges atomiques à bord des satellites : tout le système repose sur leur précision. Résultat pour un téléphone : environ 5 m par ciel dégagé, une quinzaine de mètres dans de moins bonnes conditions. L'atmosphère, qui ralentit le signal, et les reflets sur les immeubles sont les principales sources d'erreur.

**Sources :** Wikipédia (« Global Positioning System », « Error analysis for the Global Positioning System », anglais)

### III. Einstein dans ta poche, et une dépendance fragile

Les horloges des satellites ne battent pas au même rythme que les nôtres. Elles vont vite, d'abord : la relativité restreinte les ralentit d'environ 7 microsecondes par jour. Mais elles sont loin de la Terre, où la gravité est plus faible, et la relativité générale les accélère d'environ 46 microsecondes par jour. Bilan : elles avancent d'environ 38 microsecondes par jour. Sans correction, la position dériverait d'une dizaine de kilomètres par jour. Les ingénieurs ont donc réglé les horloges un tout petit peu trop lentes avant le lancement : 10,229 999 995 43 MHz au lieu de 10,23 MHz.

Aujourd'hui, d'autres systèmes existent : le russe Glonass, le chinois Beidou et l'européen Galileo. Galileo, civil, coûte environ 10 milliards d'euros ; ses satellites embarquent des horloges à maser à hydrogène, et son service haute précision, gratuit depuis 2023, atteint 20 cm. Car le GPS américain sert à bien plus qu'aux cartes : les réseaux de téléphonie, les banques et les réseaux électriques s'en servent pour dater leurs opérations. Or son signal est faible et facile à brouiller, comme le montrent les brouillages signalés dans plusieurs zones de conflit. En juillet 2019, une panne au sol a coupé Galileo pendant une semaine.

> [!success] Verdict
> Verdict : le GPS est une prouesse discrète, qui ne marche que parce qu'on a pris la relativité au sérieux. Sa faiblesse est l'envers de son succès : tant de services dépendent d'un signal venu de l'espace qu'un brouillage ou une panne peut toucher bien plus que la navigation. D'où l'intérêt de plusieurs systèmes indépendants, et d'horloges de secours au sol.

> [!warning] Prudence
> le nombre de satellites et les précisions varient selon les sources et les années. L'usage du GPS pour dater les opérations des banques et des réseaux électriques, et l'existence de Glonass et Beidou, sont de mes connaissances générales. Les 7, 46 et 38 microsecondes sont des valeurs arrondies (Wikipédia donne 7,2, 45,8 et 38,6).

**Sources :** Wikipédia (« Error analysis for the Global Positioning System », « Galileo (satellite navigation) », anglais)
