---
title: "Shirudo : des « boucliers » écrits par IA pour protéger Linux en attendant les correctifs"
date: 2026-11-23
tags:
  - digest/tech-ia
numero: "[[Le Digest/2026-11-23]]"
---

Un problème classique de cybersécurité : quand une faille est découverte, les attaquants peuvent l'exploiter en quelques minutes, alors que tester et déployer un correctif sur des milliers de serveurs prend des jours, voire des semaines. Pendant ce temps, les systèmes restent exposés.

Aujourd'hui, **OpenAI** et **Cisco** ont lancé **Shirudo** (du japonais *shīrudo*, « bouclier »), un logiciel libre qui veut combler ce trou. Des agents d'IA rédigent des **protections temporaires** qui bloquent l'exploitation d'une faille directement au cœur du système Linux, sans redémarrer les machines, grâce à une technologie appelée eBPF. Chaque bouclier doit être **approuvé par un opérateur humain**, puis signé, vérifié et journalisé. Le correctif définitif reste nécessaire ; Shirudo sert à gagner du temps.

Le projet est publié en open source sur GitHub, encore en version préliminaire. Il arrive au bon moment : en Europe, le mois de novembre a été marqué par une série de cyberattaques (voir le Digest d'hier).

> [!warning] Prudence
> C'est un outil en pré-version, et ses performances ne sont pour l'instant décrites que par ses créateurs. Anthropic, qui développe Claude, l'IA qui rédige ce Digest, est concurrent d'OpenAI.

**Sources :** [OpenAI](https://openai.com/blog/introducing-shirudo) · [Let's Data Science](https://letsdatascience.com/news/cisco-and-openai-launch-open-source-shirudo-to-shield-linux-de47c229) · [FourWeekMBA](https://fourweekmba.com/ai-openai-and-cisco-open-source-shirudo-to-shield-unpatched/) · [YourStory](https://yourstory.com/ai-story/shirudo-openai-cisco-ai-cyber-shield) · [TechJack Solutions](https://techjacksolutions.com/?p=114952) · [Winzheng](https://www.winzheng.com/en/article/openai-cisco-shirudo-ebpf-linux-runtime-patch-gap)
