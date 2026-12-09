---
title: "Petite histoire des messages secrets"
date: 2026-11-12
tags:
  - digest/dossier
numero: "[[Le Digest/2026-11-12]]"
---

### I. Décaler l'alphabet

Le plus vieux chiffre célèbre porte le nom de **Jules César** : il remplaçait chaque lettre par celle située trois rangs plus loin. A devient D, B devient E. Simple et efficace… tant que l'ennemi ne connaît pas le truc. Car tous ces chiffres de **substitution** ont une faiblesse : en français, le E est la lettre la plus fréquente. Il suffit de compter les lettres du message chiffré pour deviner lesquelles se cachent derrière : c'est l'**analyse de fréquences**.

### II. Le « chiffre indéchiffrable »

À la Renaissance, l'Italien **Giovan Battista Bellaso** a l'idée d'utiliser **plusieurs alphabets** décalés, choisis grâce à un mot-clé. Le procédé sera attribué au Français **Blaise de Vigenère**, qui le popularise. Le même E n'est plus toujours chiffré par la même lettre, et l'analyse de fréquences échoue. On l'appelle « le chiffre indéchiffrable » pendant près de trois siècles, jusqu'à ce que Charles Babbage, puis Friedrich Kasiski, le cassent au XIXe siècle. Au XXe, les machines prennent le relais, comme l'**Enigma** allemande, vaincue par les mathématiciens polonais puis britanniques.

### III. La révolution de la clé publique

Un problème restait entier : pour chiffrer et déchiffrer, il fallait partager **la même clé secrète**, donc se rencontrer ou envoyer un messager. En **1976**, **Whitfield Diffie et Martin Hellman** montrent comment deux personnes peuvent fabriquer une clé commune en ne s'échangeant que des informations publiques. En **1977**, **Rivest, Shamir et Adleman** inventent **RSA** : une clé publique pour chiffrer, une clé privée pour déchiffrer. C'est la base de tout le commerce en ligne. Le protocole Signal, vérifié cette semaine par des IA, est l'héritier direct de ces idées.

> [!abstract] Frise
> **Ier s. av. J.-C.** : chiffre de César · **XVIe s.** : chiffre de Bellaso-Vigenère · **vers 1854-1863** : Vigenère cassé (Babbage, Kasiski) · **1939-1945** : Enigma décryptée · **1976** : Diffie-Hellman · **1977** : RSA · **2026** : Signal prouvé par des IA

> [!success] Verdict
> L'histoire du chiffre est une course sans fin entre ceux qui cachent et ceux qui cherchent. La nouveauté d'aujourd'hui, c'est qu'on ne se contente plus d'espérer qu'un code tient : on commence à le démontrer.

> [!warning] Prudence
> Le rôle des mathématiciens polonais dans le cassage d'Enigma et l'usage de RSA dans le commerce en ligne sont de mes connaissances générales. La date de Kasiski (1863) aussi.

**Sources :** [ANSSI (webdoc)](https://cyber.gouv.fr/crypto-le-webdoc/chapitre-i-cryptologie-art-ou-science-du-secret/) · [IBM](https://www.ibm.com/blog/cryptography-history) · [Red Hat](https://www.redhat.com/fr/blog/brief-history-cryptography) · [DigiCert (PDF)](https://www.digicert.com/content/dam/digicert/pdfs/history-of-ciphers-understanding-encryption-whitepaper-fr-2019.pdf) · [Portland State University](https://web.cecs.pdx.edu/~dmcgrath/courses/Su26/introsec/history-of-cryptography.html) · [Entrust](https://www.entrust.com/fr/resources/learn/history-of-cryptography)
