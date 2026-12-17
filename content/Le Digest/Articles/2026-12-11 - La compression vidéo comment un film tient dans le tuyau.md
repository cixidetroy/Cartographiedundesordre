---
title: "La compression vidéo : comment un film tient dans le tuyau"
date: 2026-12-11
tags:
  - digest/dossier
numero: "[[Le Digest/2026-12-11]]"
---

*Une vidéo en haute définition non compressée, c'est environ 1,5 milliard de bits par seconde. Un service de streaming envoie la même image avec quelques millions. Le facteur trois cents qui manque, c'est la compression : une suite d'astuces mathématiques et de tromperies de l'œil, et une guerre de brevets.*

### I. Ne pas envoyer ce qui ne change pas

Première astuce : une image ressemble beaucoup à la précédente. Le décor bouge peu, un personnage se déplace un peu. Le codeur envoie donc de temps en temps une image complète, dite « I », comme une photo JPEG. Pour les suivantes, les images « P », il découpe l'image en blocs et, pour chacun, cherche où il se trouvait dans l'image d'avant : il envoie seulement ce déplacement, un « vecteur de mouvement », et la petite différence qui reste. Les images « B » font mieux encore, en s'appuyant sur une image passée et une image future. Les images complètes reviennent environ deux fois par seconde à la télévision : c'est ce qui permet de sauter n'importe où dans une vidéo.

Deuxième astuce : ce que l'œil ne voit pas, on le jette. Chaque bloc est transformé par une opération mathématique, la transformée en cosinus discrète, proposée en 1972 par l'ingénieur Nasir Ahmed. Elle range l'image en « fréquences » : les grandes zones de couleur d'un côté, les détails fins de l'autre. Or l'œil est peu sensible aux détails les plus fins : le codeur les arrondit grossièrement, ou les supprime. C'est là qu'on gagne le plus, et c'est pour cela qu'une vidéo trop compressée se met à « faire des carrés ».

> [!abstract] Frise
> **1972-1974** : La transformée en cosinus discrète (Nasir Ahmed). · **1988** : H.261, première norme vidéo utilisable, pour la visioconférence. · **1993-1995** : MPEG-1 puis MPEG-2 : vidéo CD, DVD, télévision numérique. · **2003** : H.264, même qualité que MPEG-2 pour deux fois moins de données. · **2013** : HEVC (H.265), plus efficace mais couvert de brevets. · **2018** : AV1, sans redevance, porté par les géants du web. · **2020** : VVC (H.266), dernière norme du camp historique.

**Sources :** Wikipédia (« Video compression picture types » et « Video coding format », anglais)

### II. Une norme tous les dix ans, deux fois plus efficace

Une norme vidéo ne décrit pas comment compresser, mais comment décompresser : le format du fichier et les calculs que doit faire le lecteur. Chaque fabricant est libre d'inventer un meilleur codeur, tant que n'importe quel lecteur sait le lire. Ces normes sont écrites par deux comités internationaux, celui des télécommunications (UIT) et le groupe MPEG, qui travaillent souvent ensemble.

Leur grand succès est H.264, achevé en 2003. Il atteint la qualité de MPEG-2 avec la moitié des données, ou moins. Il est partout : disques Blu-ray, Netflix, YouTube, visioconférences, caméras. En décembre 2024, 79 % des développeurs vidéo l'utilisaient encore, vingt ans après. Chaque génération gagne environ un facteur deux, mais au prix de calculs bien plus lourds pour le codeur, et d'une puce dédiée dans les téléphones pour décoder sans vider la batterie.

**Sources :** Wikipédia (« Advanced Video Coding » et « Video coding format », anglais)

### III. La guerre des brevets et la riposte AV1

Chaque norme repose sur des milliers de brevets, détenus surtout par des groupes comme Panasonic, LG ou Samsung, et regroupés dans des « pools » qui facturent des redevances. Pour H.265, les détenteurs se sont dispersés entre plusieurs pools aux conditions floues, ce qui a freiné son adoption sur le web. En 2015, Google, Amazon, Netflix, Microsoft, Mozilla, Intel et Cisco fondent l'Alliance for Open Media, et publient en 2018 AV1, un format libre de redevance. Selon les tests, il fait 10 à 30 % mieux que ses concurrents directs, mais encode beaucoup plus lentement.

Il s'impose peu à peu : YouTube l'utilise depuis 2018, et Netflix annonçait fin 2025 que 30 % de ses diffusions passaient par AV1. Mais « libre » ne veut pas dire « à l'abri » : un autre groupement réclame depuis 2019 des redevances sur des brevets qu'il juge indispensables à AV1, et des procès sont en cours en 2026.

> [!success] Verdict
> Verdict : la compression vidéo est une science de l'oubli bien choisi : ne pas répéter ce qui ne change pas, jeter ce que l'œil ne voit pas. La technique progresse d'un facteur deux par décennie ; ce qui décide quel format gagne, c'est autant le droit des brevets que les mathématiques.

> [!warning] Prudence
> le chiffre de 1,5 milliard de bits par seconde est un ordre de grandeur pour une vidéo 1080p à 30 images par seconde en couleurs 8 bits ; « quelques millions » correspond à un débit de streaming courant (connaissance générale). La dispersion des pools de H.265 est de mes connaissances générales. Les gains d'AV1 varient beaucoup selon les études citées par Wikipédia.

**Sources :** Wikipédia (« AV1 » et « Video coding format », anglais)
