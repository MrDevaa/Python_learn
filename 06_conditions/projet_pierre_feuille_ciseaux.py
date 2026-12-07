"""
PROJET 06 — PIERRE, FEUILLE, CISEAUX
====================================
Objectif : jouer UNE manche contre l'ordinateur.
(On ajoutera plusieurs manches et un score quand on connaîtra les boucles !)

Notions utilisées : input, if/elif/else, match, in, random (module vu au chap. 13)
"""

import random   # module pour le hasard (on le détaille au chapitre 13)

CHOIX = ("pierre", "feuille", "ciseaux")

print("✊ ✋ ✌️  PIERRE - FEUILLE - CISEAUX")
joueur = input("Ton choix (pierre / feuille / ciseaux) : ").strip().lower()

# Accepter aussi les raccourcis p / f / c avec match
match joueur:
    case "p":
        joueur = "pierre"
    case "f":
        joueur = "feuille"
    case "c":
        joueur = "ciseaux"

if joueur not in CHOIX:
    print(f"« {joueur} » n'est pas un choix valide. Relance le programme !")
else:
    ordi = random.choice(CHOIX)      # choisit un élément au hasard
    print(f"Tu joues {joueur}, l'ordinateur joue {ordi}.")

    if joueur == ordi:
        print("🤝 Égalité !")
    elif (
        (joueur == "pierre" and ordi == "ciseaux")
        or (joueur == "feuille" and ordi == "pierre")
        or (joueur == "ciseaux" and ordi == "feuille")
    ):
        print("🎉 Tu as gagné !")
    else:
        print("💻 L'ordinateur a gagné...")

# ---------------------------------------------------------------------------
# 💡 AMÉLIORATIONS POSSIBLES :
#   1. Ajouter "lézard" et "Spock" (règles de "Pierre-Feuille-Ciseaux-Lézard-Spock").
#   2. Après le chapitre 07 : jouer en 3 manches gagnantes avec un score.
#   3. Après le chapitre 10 : remplacer la grosse condition par un dictionnaire
#      { "pierre": "ciseaux", "feuille": "pierre", "ciseaux": "feuille" }  (qui bat qui).
# ---------------------------------------------------------------------------
