---
title: "Prouver qu'un logiciel ne plante jamais : Claude s'y est attaqué à grande échelle"
date: 2026-10-29
tags:
  - digest/tech-ia
numero: "[[Le Digest/2026-10-29]]"
---

Le 22 octobre, l'équipe « Frontier Red Team » d'**Anthropic** et la jeune entreprise **Theorem** ont publié une recherche hors normes. Pendant quelques semaines, Claude a écrit des **preuves mathématiques** que 239 points d'entrée de 123 bibliothèques open source ne plantent jamais, pour toute entrée de moins de 64 Mo. Ces bibliothèques viennent d'OSS-Fuzz, le programme de Google qui les bombarde de données aléatoires depuis des années, des milliers de milliards de tests en tout.

Une preuve n'est pas un test : un test essaie des cas, une preuve couvre tous les cas. Ici, chaque preuve porte sur le programme compilé, instruction par instruction, et un vérificateur indépendant, **Rocq**, accepte ou rejette chaque preuve. Pas besoin qu'un humain relise les 180 millions de lignes produites.

En chemin, Claude a trouvé des centaines de bugs que les tests aléatoires n'avaient jamais atteints, parce qu'ils demandent des entrées très particulières. Il les a corrigés, puis a prouvé les versions corrigées. Les preuves sont publiques.

> [!warning] Prudence
> Anthropic prévient elle-même : « formellement vérifié » ne veut pas dire « sans bug ». Les preuves portent sur des programmes compilés pour une puce RISC-V, sans plusieurs fils d'exécution, alors que la plupart des gens utilisent ces bibliothèques sur x86 ou ARM. Anthropic est l'entreprise qui développe Claude, l'IA qui rédige ce Digest.

**Sources :** [Unite.AI](https://www.unite.ai/anthropic-says-claude-proved-security-properties-across-123-libraries/) · [AI Weekly](https://aiweekly.co/node/20009) · [Interesting Engineering](https://interestingengineering.com/ai-robotics/claude-formal-verification-software-security) · [Let's Data Science](https://letsdatascience.com/blog/claude-wrote-180-million-lines-of-proofs-only-on-risc-v)
