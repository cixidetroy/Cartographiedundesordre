---
title: "OpenAI affirme qu'une de ses IA a démontré la conjecture de Beal, un problème à un million de dollars"
date: 2026-12-17
tags:
  - digest/tech-ia
numero: "[[Le Digest/2026-12-17]]"
---

Le 15 décembre, sans annonce officielle, OpenAI a déposé quatre manuscrits sur son dépôt public de mathématiques, sur GitHub. Le principal, de 45 pages, présente une démonstration de la conjecture de Beal, produite par un modèle interne de l'entreprise, non commercialisé et sans nom. Cette conjecture, proposée en 1993 par le banquier américain Andrew Beal, dit ceci : si x<sup>a</sup> + y<sup>b</sup> = z<sup>c</sup> avec des nombres entiers positifs et des exposants a, b, c tous au moins égaux à 3, alors x, y et z ont forcément un facteur premier commun. Quand les trois exposants sont égaux, on retrouve le grand théorème de Fermat. Un prix d'un million de dollars attend la première démonstration ou le premier contre-exemple.

Comment ça marche ? Le texte ramène d'abord le problème aux cas où x, y et z n'ont pas de facteur commun, puis sépare deux cas. Le premier est réglé par une recherche sur ordinateur : 271 433 350 paires testées, sans aucun contre-exemple. Le second utilise les « entiers d'Eisenstein », des nombres complexes construits à partir d'une racine cubique de 1, et un raisonnement par descente : on montre qu'une solution en fabriquerait une plus petite, et ainsi de suite sans fin, ce qui est impossible. À côté, une version écrite en Lean, un langage où un ordinateur vérifie chaque étape logique, démontre le théorème central par un autre chemin, et en tire le théorème de Fermat.

Les limites : aucun mathématicien extérieur n'a encore validé le texte. Le code Lean tourne sans erreur, mais il faut vérifier que l'énoncé formalisé est bien la conjecture, et que l'article tient debout. OpenAI prévient elle-même que ses résultats non formalisés peuvent contenir des erreurs, et que certains calculs repris d'articles anciens n'ont pas été revérifiés. Le prix, lui, ne sera versé qu'après une publication dans une revue à comité de lecture, suivie de deux ans d'acceptation par la communauté.

**En bref :** Apple a publié ses classements 2026 de l'App Store : aux États-Unis, ChatGPT est l'application gratuite la plus téléchargée sur iPhone, devant Gemini, et Claude, Grok et Muse figurent aussi en haut du classement ; en Europe aussi, les assistants d'IA dominent.

> [!warning] Prudence
> la démonstration est une affirmation d'OpenAI, ni relue ni publiée dans une revue ; je n'ai pas lu les manuscrits, seulement des articles qui les décrivent. Le métier d'Andrew Beal et le lien avec la démonstration de Fermat par Andrew Wiles (1994) sont de mes connaissances générales.

**Sources :** Unite.AI (15 décembre), Crypto Briefing (15 décembre), Euronews (16 décembre) ; MacDailyNews et iDrop News (10 décembre)
