"""
PROJET 07 (bis) — LE JEU DU COCHON (dés) 🐷
==========================================
Règles : à ton tour, tu lances un dé autant de fois que tu veux.
  - Chaque lancer s'ajoute à ton score du tour.
  - Si tu fais 1, tu perds TOUT le score du tour et c'est au suivant.
  - Si tu t'arrêtes, ton score du tour s'ajoute à ton score total.
Le premier à 50 points gagne.

Notions utilisées : boucles imbriquées, while, break, listes simples, random
"""

import random

OBJECTIF = 50

nb_joueurs = 0
while not 2 <= nb_joueurs <= 4:
    saisie = input("Nombre de joueurs (2 à 4) : ")
    if saisie.isdigit():
        nb_joueurs = int(saisie)

scores = [0] * nb_joueurs          # une liste de zéros : [0, 0, ...] (chapitre 08)
partie_finie = False

while not partie_finie:
    for joueur in range(nb_joueurs):
        print(f"\n🎲 Tour du joueur {joueur + 1} (score total : {scores[joueur]})")
        score_tour = 0

        while True:
            choix = input("Lancer le dé ? (o/n) ").strip().lower()
            if choix != "o":
                break
            de = random.randint(1, 6)
            print(f"  Tu as fait {de}")
            if de == 1:
                print("  🐷 Oups ! Tu perds les points de ce tour.")
                score_tour = 0
                break
            score_tour += de
            print(f"  Score du tour : {score_tour}")

        scores[joueur] += score_tour
        print(f"  ➜ Score total du joueur {joueur + 1} : {scores[joueur]}")

        if scores[joueur] >= OBJECTIF:
            print(f"\n🏆 Le joueur {joueur + 1} gagne avec {scores[joueur]} points !")
            partie_finie = True
            break

print("\nScores finaux :")
for i, s in enumerate(scores, start=1):
    print(f"  Joueur {i} : {s}")

# ---------------------------------------------------------------------------
# 💡 AMÉLIORATIONS POSSIBLES :
#   1. Demander le prénom de chaque joueur.
#   2. Ajouter un joueur "ordinateur" qui s'arrête dès qu'il a 15 points dans le tour.
#   3. Jouer avec deux dés : un double 1 remet le score total à zéro !
# ---------------------------------------------------------------------------
