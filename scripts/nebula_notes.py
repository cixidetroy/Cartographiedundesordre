"""Crée les notes annuelles du parcours Nebula dans le vault (une fois ; ne réécrit jamais une note existante,
sauf pour AJOUTER la section parcours si elle manque). Usage : python3 nebula_notes.py <dossier Prix nebula>"""
import sys, os
from nebula_laureats import L, CATS

LIBELLE = dict(CATS)
DOSSIER = sys.argv[1]
# Œuvres déjà découvertes : (année, titre original) -> (statut, note, fiche)
ETAT = {
 (1965, "He Who Shapes"): ("lu", "7,5", ""),
 (1965, "The Saliva Tree"): ("lu", "5,5", ""),
 (1965, "The Doors of His Face, the Lamps of His Mouth"): ("lu", "6,5", ""),
 (1965, "\"Repent, Harlequin!\" Said the Ticktockman"): ("lu", "6,5", ""),
 (2002, "American Gods"): ("lu", "4", ""),
 (2011, "The Paper Menagerie"): ("lu", "9", "La Ménagerie de papier (nouvelle)"),
 (2011, "The Man Who Bridged the Mist"): ("lu", "5", "Un Pont sur la brume de Kij Johnson"),
 (2016, "Seasons of Glass and Iron"): ("lu", "", "Seasons of Glass and Iron"),
 (2019, "A Song for a New Day"): ("lu", "8", "A song for a new day - Sarah Pinsker"),
 (2019, "This Is How You Lose the Time War"): ("lu", "8", "Les Oiseaux du temps"),
 (2019, "Carpe Glitter"): ("lu", "4", "Carpe Glitter"),
 (2019, "Give the Family My Love"): ("lu", "5,5", "Give the Family My Love"),
 (2022, "Babel"): ("lu", "8", "R. F. Kuang - Babel"),
 (2022, "Even Though I Knew the End"): ("lu", "8", ""),
 (2022, "If You Find Yourself Speaking to God, Address God with the Informal You"): ("lu", "8,5", ""),
 (2022, "Rabbit Test"): ("lu", "8", "The rabbit test, by Samantha Mills"),
 (2022, "Ruby Finley vs. the Interstellar Invasion"): ("lu", "7", ""),
 (2022, "Everything Everywhere All at Once"): ("vu", "", ""),
 (2025, "Laser Eyes Ain't Everything"): ("lu", "6", "Laser Eyes Ain't Everything"),
 (2025, "Blue Prince"): ("joué", "", ""),
}
A_FAIRE = {"scenario": "à voir", "bradbury": "à voir", "jeu": "à jouer"}

def cellule(s): return s.replace("|", "/")

def section(an):
    lignes = ["## Parcours", "",
              "Statuts possibles : à lire / à voir / à jouer, envie, en cours, lu / vu / joué, abandonné. Note sur 10.", "",
              "<!-- parcours -->",
              "| Catégorie | Œuvre | Titre français | Auteur·ice | Statut | Note | Fiche |",
              "|---|---|---|---|---|---|---|"]
    ordre = [c for c, _ in CATS]
    for a, c, vo, fr, aut in sorted((x for x in L if x[0] == an), key=lambda x: ordre.index(x[1])):
        st, note, fiche = ETAT.get((a, vo), (A_FAIRE.get(c, "à lire"), "", ""))
        lien = f"[[{fiche}]]" if fiche else ""
        lignes.append(f"| {LIBELLE[c]} | {cellule(vo)} | {cellule(fr)} | {cellule(aut)} | {st} | {note} | {lien} |")
    if an == 1970:
        lignes.append("")
        lignes.append("Pas de prix de la nouvelle courte cette année-là.")
    lignes += ["<!-- /parcours -->", ""]
    return "\n".join(lignes)

def entete(an):
    prec = f"[[Prix Nebula {an-1}|← {an-1}]] · " if an > 1965 else ""
    suiv = f" · [[Prix Nebula {an+1}|{an+1} →]]" if an < 2025 else ""
    return (f"---\ntags:\n  - sf/nebula\nnebula: {an}\n---\n"
            f"{prec}[[Prix Nebula]]{suiv}\n\n"
            f"Prix Nebula {an} : œuvres parues en {an}, prix remis en {an+1}.\n\n")

EXISTANTES = {1965: "Prix Nebula 1965.md", 2019: "Prix Nebula 2019/Prix Nebula 2019.md",
              2022: "Prix Nebula 2022/Prix Nebula 2022.md"}
DOSSIERS = {2016: "Prix nebula 2016", 2025: "Prix Nebula 2025"}
crees, completees = 0, 0
for an in range(1965, 2026):
    if an in EXISTANTES:
        p = os.path.join(DOSSIER, EXISTANTES[an])
        t = open(p, encoding="utf-8").read()
        if "<!-- parcours -->" in t: continue
        if "nebula:" not in t.split("---")[1] if t.startswith("---") else True:
            t = t.replace("tags:\n  - sf/nebula\n", f"tags:\n  - sf/nebula\nnebula: {an}\n", 1)
        open(p, "w", encoding="utf-8").write(t.rstrip() + "\n\n" + section(an))
        completees += 1
        continue
    sous = DOSSIERS.get(an, "Années")
    os.makedirs(os.path.join(DOSSIER, sous), exist_ok=True)
    p = os.path.join(DOSSIER, sous, f"Prix Nebula {an}.md")
    if os.path.exists(p): continue
    open(p, "w", encoding="utf-8").write(entete(an) + section(an))
    crees += 1
print(f"{crees} notes créées, {completees} complétées")

HUB = os.path.join(DOSSIER, "Prix Nebula.md")
if not os.path.exists(HUB):
    annees = "\n".join(
        "- " + " · ".join(f"[[Prix Nebula {a}|{a}]]" for a in range(d, min(d + 10, 2026)) if a >= 1965)
        for d in range(1960, 2030, 10))
    open(HUB, "w", encoding="utf-8").write(f"""---
tags:
  - sf/nebula
---
# Prix Nebula

Mon parcours : lire, regarder et jouer tous les lauréats du prix Nebula, depuis le premier (1965).
Une partie suit l'ordre chronologique, l'autre est libre : je pioche ce qui me tente.

Comment ça marche :
- chaque année a sa note, avec un tableau « Parcours » ;
- je change le **Statut** (à lire, envie, en cours, lu, abandonné ; vu / joué pour les films et les jeux), j'ajoute ma **Note** sur 10 et le lien vers ma **Fiche** ;
- chaque nuit, la page « Parcours Nebula » du site se met à jour toute seule.

Le prix porte l'année de parution des œuvres ; il est remis l'année suivante.

## Les années
{annees}

[[Introduction]]
""")
    print("note Prix Nebula créée")
