---
title: "Où passe l'énergie quand on freine ?"
date: 2026-12-04
tags:
  - digest/physique
  - physique/mecanique
numero: "[[Le Digest/2026-12-04]]"
---

Un objet qui roule possède une **énergie de mouvement**, l'énergie cinétique : la moitié de sa masse multipliée par sa vitesse au carré. Pour s'arrêter, il faut s'en débarrasser. Dans un freinage classique, les plaquettes frottent sur les disques, et toute cette énergie devient de la **chaleur**, perdue dans l'air. C'est pourquoi les freins chauffent, parfois jusqu'à rougir sur les voitures de course.

Au port de Hambourg, une start-up autrichienne, REPS, teste depuis novembre 2025 une autre idée : récupérer une partie de cette énergie **dans la route**. Des plaques d'acier, légèrement surélevées et soutenues par des aimants qui se repoussent, s'enfoncent sous le poids des camions qui freinent avant d'entrer dans un dépôt de conteneurs. Ce mouvement entraîne un générateur. Bilan annoncé : plus de 115 000 camions et plus de 6 700 kWh produits.

Faisons le calcul : cela fait environ **0,06 kWh par camion**. Or un camion de 15 tonnes roulant à 20 km/h possède justement à peu près cette énergie cinétique (environ 230 kilojoules). Autrement dit, chaque passage récupère l'équivalent de l'énergie d'un camion lent. Pour se donner une idée, un foyer français consomme plusieurs milliers de kWh par an : le procédé n'a de sens qu'aux endroits où passent des milliers de poids lourds qui freinent de toute façon.

> [!example] À tester
> Après avoir descendu une pente à vélo en freinant, touche (prudemment) la jante ou le disque de frein : il est chaud. C'est ton énergie de mouvement, transformée en chaleur. La quantité d'énergie dépend du **carré** de la vitesse : freiner depuis 30 km/h dégage environ deux fois plus de chaleur que depuis 20 km/h.

> [!warning] Prudence
> Calculs vérifiés en Python : 6 700 / 115 000 ≈ 0,058 kWh ≈ 210 kJ par camion ; ½ × 15 000 kg × (20 km/h)² ≈ 231 kJ ; (30/20)² = 2,25. Les chiffres de production viennent de l'entreprise, pas d'une évaluation indépendante. La consommation d'un foyer est un ordre de grandeur de mes connaissances générales.

**Sources :** [Euronews](https://www.euronews.com/2026/12/04/heavy-trucks-for-clean-electricity-how-roads-can-become-power-plants) · [Renewable Energy Magazine](https://www.renewableenergymagazine.com/miscellaneous/cleantech-reps-gets-23-6-million-to-20260522) · [Sovereign Magazine](https://www.sovereignmagazine.com/article/austrian-startup-reps-secures-backing-to-turn-roads-into-power-plants) · calcul personnel
