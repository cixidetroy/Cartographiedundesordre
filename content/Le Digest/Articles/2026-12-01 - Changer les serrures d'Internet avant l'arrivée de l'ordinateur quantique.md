---
title: "Changer les serrures d'Internet avant l'arrivée de l'ordinateur quantique"
date: 2026-12-01
tags:
  - digest/dossier
numero: "[[Le Digest/2026-12-01]]"
---

*Tout ce qui est « sécurisé » sur Internet repose sur des problèmes mathématiques très difficiles. Un ordinateur quantique pourrait en résoudre certains. D'où un chantier mondial : remplacer les serrures avant que quelqu'un ne fabrique la clé.*

### I. Les serrures d'aujourd'hui

Quand tu te connectes à ta banque, ton téléphone et le serveur s'échangent des clés secrètes grâce à la **cryptographie à clé publique**. Sa sécurité repose sur des problèmes que les ordinateurs actuels mettent un temps astronomique à résoudre, comme retrouver les deux grands nombres premiers dont un nombre géant est le produit (c'est le principe du système RSA). Mais en 1994, le mathématicien Peter **Shor** a montré qu'un ordinateur quantique assez puissant résoudrait ces problèmes très vite. Un tel ordinateur n'existe pas encore. Mais certains craignent la stratégie « **stocker maintenant, déchiffrer plus tard** » : enregistrer aujourd'hui des messages chiffrés pour les lire dans vingt ans.

### II. De nouvelles serrures

D'où la cryptographie **post-quantique** : des méthodes qui tournent sur nos ordinateurs actuels, mais reposent sur des problèmes qu'on croit difficiles même pour un ordinateur quantique. En août 2024, l'agence américaine NIST a publié ses trois premiers standards, dont **ML-KEM** (pour échanger des clés) et **ML-DSA** (pour signer). Tous deux reposent sur les **réseaux** : en gros, des équations linéaires où l'on a ajouté de petites erreurs aléatoires, ce qui rend la solution très difficile à retrouver. Un troisième standard repose sur une autre idée, les fonctions de hachage. Le chiffrement « symétrique », comme l'AES, résiste mieux : il suffit de doubler la taille des clés.

### III. Ne pas mettre tous ses œufs dans le même panier

Les résultats d'Anthropic rappellent pourquoi les spécialistes recommandent des systèmes **hybrides**, qui combinent un algorithme post-quantique et un algorithme classique : si l'un tombe, l'autre protège encore. Cela s'est déjà produit : en 2022, un candidat post-quantique, SIKE, a été cassé en quelques heures sur un ordinateur ordinaire, mais les tests hybrides de Google sont restés protégés par leur couche classique. Signal et Apple utilisent déjà de tels systèmes pour leurs messageries.

> [!abstract] Frise
> **1977** : invention de RSA · **1994** : algorithme de Shor · **2016** : lancement du concours du NIST · **2022** : SIKE cassé · **Août 2024** : premiers standards post-quantiques (ML-KEM, ML-DSA, SLH-DSA) · **Mars 2025** : sélection de HQC · **30 novembre 2026** : Anthropic publie une attaque théorique sur les réseaux structurés

> [!success] Verdict
> La transition post-quantique est une course de fond, pas une panique : aucun ordinateur quantique ne casse aujourd'hui nos chiffrements. Mais comme on ne sait jamais quelle serrure lâchera, la bonne stratégie est la diversité : plusieurs familles d'algorithmes, combinées, et la capacité d'en changer vite.

> [!warning] Prudence
> Faits tirés de Wikipédia (« Post-quantum cryptography »), qui date l'article de Shor de 1995-1997 (publication), alors qu'il est souvent daté de 1994 (présentation). RSA 1977, le concours du NIST en 2016 et la durée du cassage de SIKE (quelques heures) sont de mes connaissances générales. L'explication des réseaux est très simplifiée.

**Sources :** [Wikipédia (Post-quantum cryptography)](https://en.wikipedia.org/wiki/Post-quantum_cryptography) · [Mobile World Live](https://www.mobileworldlive.com/ai-cloud/anthropic-ai-model-exposes-encryption-weaknesses/)
