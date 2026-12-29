---
title: "Des pirates nord-coréens ont utilisé ChatGPT, Gemini, Claude et Grok pour voler plus de 400 millions de dollars"
date: 2026-12-28
tags:
  - digest/tech-ia
numero: "[[Le Digest/2026-12-28]]"
---

Le 26 décembre, le *Wall Street Journal* a raconté de l'intérieur une opération de pirates nord-coréens que le FBI appelle « FaceStealer », le voleur de visages. Le FBI lui attribue plus de 400 millions de dollars de cryptomonnaies volées. Le journal a pu examiner un serveur des pirates : il contenait des fichiers de plus de 1 400 victimes, et l'historique d'un an de navigation, avec les titres des conversations tenues avec des chatbots américains. Gemini a servi 121 jours, ChatGPT 107, Claude 49 et Grok 39.

La ruse : les pirates prennent le compte d'une personne que la victime connaît et l'invitent à une visioconférence. Le visage familier apparaît, mais « le son ne marche pas ». On demande alors à la victime de coller une commande dans son ordinateur pour réparer : c'est un logiciel espion. Les pirates filment sa webcam en cachette, et la vidéo sert d'appât pour la victime suivante. Les chatbots les aidaient à chaque étape : programmer de faux liens de réunion, capturer des mots de passe, accéder à des portefeuilles de cryptomonnaies, trier les fichiers volés. Quand un modèle refusait d'écrire un code suspect, un pirate se faisait passer pour un directeur technique voulant surveiller ses employés.

Anthropic et OpenAI disent avoir fermé les comptes liés à FaceStealer cette année ; Google rappelle que son IA est interdite pour les cyberattaques ; xAI n'a pas répondu. Le FBI a démantelé une partie de l'infrastructure en novembre, mais le serveur examiné a fonctionné jusqu'au 12 décembre et fait encore plus de 50 victimes la dernière semaine. Le conseil du FBI : vérifier une réunion par un autre canal, et ne jamais coller de code pour « réparer le son ».

**En bref :** Google a découvert une porte dérobée cachée depuis un an dans anacron, un petit programme Linux qui lance des tâches planifiées ; introduite par un contributeur sous couvert d'une nouvelle fonction, elle permettait d'exécuter un code précis avec tous les droits. Elle touchait Debian en test, Kali et Ubuntu 26.10, mais pas les versions stables ; les correctifs sont sortis le 25 décembre.

> [!warning] Prudence
> le nombre de victimes et l'usage des chatbots viennent des données examinées par le *Wall Street Journal*, que je n'ai pas lu directement ; les 400 millions et le nom FaceStealer viennent du FBI. Pour anacron, Google ne signale aucune exploitation connue, ce qui ne prouve pas qu'il n'y en a pas eu.

**Sources :** The Next Web (26 décembre), Clubic (27 décembre), d'après le *Wall Street Journal* ; Tenable (FAQ CVE-2026-159651), Security Affairs
