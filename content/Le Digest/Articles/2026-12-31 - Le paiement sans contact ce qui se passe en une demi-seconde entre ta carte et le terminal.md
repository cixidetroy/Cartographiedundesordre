---
title: "Le paiement sans contact : ce qui se passe en une demi-seconde entre ta carte et le terminal"
date: 2026-12-31
tags:
  - digest/dossier
numero: "[[Le Digest/2026-12-31]]"
---

*On approche la carte, un bip, c'est payé. Ce geste banal cache une petite merveille : une puce sans pile, alimentée par le terminal, qui calcule un code secret différent à chaque achat. Pourquoi c'est sûr, et où sont les failles.*

### I. De la carte à puce française au « bip »

L'histoire commence en France dans les années 1970. L'inventeur Roland Moreno dépose les brevets d'une carte à mémoire protégée, et chez Bull, l'ingénieur Michel Ugon conçoit une carte avec un vrai petit processeur. L'idée clé : le code secret est vérifié par la puce elle-même, et la puce se bloque après trop d'erreurs. Les cartes bancaires françaises passent toutes à la puce en 1992. Au milieu des années 1990, Europay, Mastercard et Visa en font une norme mondiale, EMV.

Le sans-contact arrive ensuite. Dès 1997, des stations-service américaines testent un porte-clés de paiement, et Hong Kong lance la carte de transport Octopus. Les premières cartes bancaires sans contact se répandent au Royaume-Uni à partir de 2007, puis en France dans les années 2010. Le plafond français passe de 20 à 30 €, puis à 50 € le 11 mai 2020, au premier jour du déconfinement, pour éviter de toucher les terminaux.

> [!abstract] Frise
> **1974** : Premiers brevets de Roland Moreno sur la carte à mémoire. · **1992** : Toutes les cartes bancaires françaises ont une puce. · **1997** : Premiers paiements sans contact (Speedpass, carte Octopus). · **2007** : Premières cartes bancaires sans contact au Royaume-Uni. · **2014** : Apple Pay : le téléphone remplace la carte. · **2020** : Plafond français relevé à 50 € pendant le Covid.

**Sources :** Wikipédia (« Carte à puce », « Paiement sans contact », français ; « Contactless payment », anglais)

### II. Une puce sans pile qui calcule un code à usage unique

La carte n'a pas de batterie. Le terminal émet un champ magnétique qui oscille à 13,56 MHz. Dans la carte, une antenne, une simple boucle de fil, capte ce champ : par induction, il y apparaît un courant qui suffit à alimenter la puce. C'est pour cela qu'il faut approcher la carte à quelques centimètres : au-delà de 4 cm environ, le champ est trop faible. Carte et terminal échangent ensuite des données en modulant ce même champ : c'est la technologie NFC, pour « communication en champ proche ».

Pour payer, le terminal envoie à la carte le montant et un nombre tiré au hasard. La puce combine ces données avec une clé secrète, gravée en elle et impossible à lire de l'extérieur, et calcule une signature : un « cryptogramme ». La banque, qui connaît la clé, vérifie la signature. Ce cryptogramme ne sert qu'une fois : quelqu'un qui l'intercepterait ne pourrait pas le réutiliser pour un autre achat. Avec un téléphone, on va plus loin : le vrai numéro de carte est remplacé par un numéro de substitution, un « jeton », propre à l'appareil.

**Sources :** Wikipédia (« EMV », « Contactless payment », anglais)

### III. Les failles, et pourquoi on demande parfois le code

Le sans-contact n'est pas parfait. Le numéro de carte et sa date d'expiration restent lisibles à distance ; en 2012, un chercheur français a montré qu'avec une antenne amplifiée, on pouvait lire certaines données jusqu'à 1,5 m. Après une étude de la CNIL, le nom du porteur et l'historique des achats ont été retirés des puces. Autre faille, l'« attaque par relais » : deux complices, l'un près de ta carte, l'autre près d'un terminal, font passer les signaux par téléphone, comme une rallonge. En 2020, des chercheurs de l'école polytechnique de Zurich ont même réussi, de cette façon, à contourner le code sur certaines cartes.

D'où les garde-fous : un plafond par achat, et un plafond cumulé, souvent cinq paiements ou 250 €, après lequel le terminal exige le code. La fraude reste faible, de l'ordre de deux paiements frauduleux pour 10 000, et c'est la banque qui la rembourse. Avec un téléphone, le code de la carte est remplacé par le déverrouillage du téléphone (empreinte, visage) : c'est pourquoi on peut y payer plus cher sans taper de code.

> [!success] Verdict
> Verdict : le sans-contact est plus sûr qu'il n'en a l'air, grâce au code à usage unique calculé par la puce ; ses vraies limites sont la lecture à courte distance et l'attaque par relais, que les plafonds rendent peu rentables. Le maillon faible reste souvent l'humain, à qui l'on soutire ses codes par téléphone.

> [!warning] Prudence
> le chiffre de fraude (0,019 %) date d'avant le passage du plafond à 50 € et vient de l'Observatoire de la sécurité des moyens de paiement, cité par Wikipédia ; le plafond cumulé dépend des banques. Le détail du calcul du cryptogramme est simplifié.

**Sources :** Wikipédia (« Paiement sans contact », français ; « EMV », anglais)
