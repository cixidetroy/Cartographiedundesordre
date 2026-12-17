---
title: "Gemini Transcribe : Google veut une transcription de la voix qui se trompe moins"
date: 2026-12-15
tags:
  - digest/tech-ia
numero: "[[Le Digest/2026-12-15]]"
---

Le 10 décembre, Google a lancé deux modèles de reconnaissance de la parole, qui transforment la voix en texte. Le premier, Gemini Transcribe 1, travaille sur des enregistrements : 93 langues, jusqu'à 8 heures d'audio d'un coup, l'heure exacte de chaque mot, et jusqu'à huit personnes distinguées quand plusieurs parlent (pour les enregistrements de moins de 15 minutes). Le second, Transcribe Live 1, transcrit en direct, par exemple un appel téléphonique ou une conversation avec un assistant vocal, en 88 langues. Google s'en sert déjà pour les sous-titres automatiques de YouTube et dans l'application Gemini.

Comment ça marche ? Ce ne sont pas des logiciels construits de zéro : ce sont des versions de son grand modèle Gemini 3 Pro, réentraînées pour passer du son au texte. Le modèle « écoute » le son découpé en courts morceaux et écrit le texte le plus probable, en s'aidant du sens de la phrase pour choisir entre deux mots qui se ressemblent. On peut lui fournir jusqu'à 1 000 mots rares à reconnaître (noms propres, jargon médical…). La version en direct est réglée pour le son compressé du téléphone, les bruits de fond et les codes de lettres et de chiffres. La qualité se mesure au « taux d'erreur sur les mots », la part de mots mal transcrits, oubliés ou ajoutés : 2,2 % pour Transcribe 1 (contre 2,6 % pour la version précédente), 2,6 % en direct pour Live 1 (contre 4,0 %). Prix annoncé : environ 0,19 dollar par heure d'enregistrement, 0,38 dollar en direct.

Les limites : ces chiffres viennent de Google et de classements publics (Artificial Analysis, Voice Arena), pas d'un test indépendant détaillé. Au-delà de 15 minutes, la séparation des voix n'est pas garantie. Et comme tout modèle de ce type, il peut « halluciner », c'est-à-dire écrire des mots qui n'ont pas été prononcés, et il reste moins précis pour les accents et dialectes peu représentés dans ses données.

**En bref :** l'allemand Black Forest Labs, connu pour ses modèles d'images FLUX, rachète mimic, une jeune entreprise issue de l'école polytechnique de Zurich qui fabrique des mains robotiques, pour un montant à neuf chiffres ; elle devient « Black Forest Labs Robotics » et veut faire apprendre des gestes d'usine aux robots grâce à ses modèles de vidéo.

> [!warning] Prudence
> les performances et le prix viennent de Google (repris par eWeek) ; je n'ai pas trouvé de test indépendant. L'explication du fonctionnement est un principe général : Google ne détaille pas l'architecture. Le montant du rachat de mimic n'est pas précisé au-delà de « neuf chiffres ».

**Sources :** blog de Google (10 décembre), eWeek (11 décembre) ; Tech.eu (10 décembre), The Next Web
