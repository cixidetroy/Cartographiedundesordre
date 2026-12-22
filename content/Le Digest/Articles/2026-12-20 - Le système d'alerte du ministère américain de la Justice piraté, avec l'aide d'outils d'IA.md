---
title: "Le système d'alerte du ministère américain de la Justice piraté, avec l'aide d'outils d'IA"
date: 2026-12-20
tags:
  - digest/tech-ia
numero: "[[Le Digest/2026-12-20]]"
---

Le 16 décembre, le ministère américain de la Justice a confirmé à l'agence Reuters une intrusion dans un « système ancien, en cours de retrait ». Il l'a mis hors ligne, ouvert une enquête, et dit n'avoir constaté aucune interruption de service notable. D'après le magazine *Forbes* et la société de cybersécurité Gambit Security, il s'agit de la plateforme d'alertes d'urgence du ministère. Les pirates y auraient copié des fichiers et des bases de données : comptes d'utilisateurs, mots de passe chiffrés, numéros de téléphone et SMS.

Comment ça marche, dans les grandes lignes : la porte d'entrée est une faille baptisée NemesIIS, dans une technologie de Microsoft qui fait tourner beaucoup de sites web anciens. Elle permet de lancer des commandes à distance, sans mot de passe. Microsoft l'a corrigée le 8 décembre, mais les attaques auraient commencé quelques heures plus tard. Gambit a découvert l'intrusion parce que les pirates avaient laissé leurs journaux de travail ouverts sur un serveur. On y voit l'usage d'Artex, un outil qui fait travailler ensemble plusieurs modèles d'IA pour repérer les machines vulnérables. Selon Gambit, les pirates ont passé en revue 5 620 adresses du ministère, en ont testé environ 3 200 et trouvé deux serveurs faibles.

Ce que ça change, et les limites : la vitesse. Une autre société, Infrawatch, décrit un attaquant parlant chinois qui a pénétré 81 serveurs de 65 administrations américaines en moins de 13 heures, « probablement » avec Artex. Microsoft signale aussi un ver informatique qui exploite la faille. Mais le ministère n'a confirmé ni le nom du système, ni le rôle de l'IA, ni l'ampleur du vol, et rien ne prouve que les deux attaques aient le même auteur. La leçon reste classique : un correctif ne protège que ceux qui l'installent, et l'IA réduit le temps dont ils disposent.

**En bref :** selon Eurostat, 33 % des entreprises de l'Union européenne utilisent désormais l'IA, le Danemark et les Pays-Bas en tête. Aux États-Unis, l'assureur Allstate attribue à des cyberattaques menées avec des outils d'IA une longue panne de ses services depuis le 18 novembre ; il a annulé des pénalités de retard et rétabli des contrats expirés.

> [!warning] Prudence
> le nom du système, les données volées et le rôle d'Artex viennent de Gambit Security et de *Forbes*, pas du ministère. Le lien entre Artex et l'attaque des 81 serveurs n'est que « probable » selon Infrawatch. La brève Allstate ne vient que d'un seul site spécialisé.

**Sources :** Hackread (18 décembre), Cybersecurity News (17 décembre), GovInfoSecurity (17 décembre) ; Euronews (19 décembre)
