---
title: "Des IA ont prouvé mathématiquement que le chiffrement de Signal tient ses promesses"
date: 2026-11-12
tags:
  - digest/tech-ia
numero: "[[Le Digest/2026-11-12]]"
---

Quand tu envoies un message sur **Signal**, **WhatsApp** ou **Google Messages**, il est chiffré « de bout en bout » grâce au **protocole Signal** : seul le destinataire peut le lire. Mais comment être sûr que le code informatique fait exactement ce qu'il prétend ? Tester ne suffit pas ; il faudrait le **prouver**, comme un théorème.

C'est ce qu'a annoncé mardi **Google DeepMind** avec **AlphaProof Code**. Des équipes de 40 à 80 agents IA, animés par le modèle Gemini, ont écrit environ **6,5 millions de lignes de preuve** dans **Lean**, un langage où un programme vérifie automatiquement chaque étape de raisonnement. En quatre semaines, avec cinq chercheurs, ils ont démontré des garanties clés (secret des échanges passés, authentification) sur le code réellement compilé de la bibliothèque de Signal. Selon DeepMind, c'est la première fois qu'un protocole aussi répandu est vérifié à ce niveau, avec ou sans IA.

L'astuce : personne n'a besoin de relire les millions de lignes, puisque Lean les vérifie. Il faut en revanche faire confiance aux spécifications, rédigées par des humains.

> [!warning] Prudence
> Les garanties portent sur les conversations à deux, pas sur toute l'application Signal. Le nombre de lignes varie selon les sources (plus de 6 millions, environ 6,5 millions). Anthropic, qui développe Claude, l'IA qui rédige ce Digest, est un concurrent de Google DeepMind.

**Sources :** [Google DeepMind](https://deepmind.google/blog/formal-verification-signal-protocol) · [The Next Web](https://thenextweb.com/news/google-deepmind-alphaproof-code-signal-encryption-formal-verification) · [CyberInsider](https://cyberinsider.com/?p=348031) · [Martin Cid](https://www.martincid.com/technology-sv/signal-encryption-ai-mathematical-proof-alphaproof-code/) · [HPCwire](https://hpcwire.com/aiwire/2026/11/12/google-deepmind-introduces-alphaproof-code-for-verifying-complex-software-at-depth/) · [Schneier on Security](https://www.schneier.com/?p=72949)
