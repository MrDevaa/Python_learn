"""
PROJET 07 — LE NOMBRE MYSTÈRE
=============================
Objectif : l'ordinateur choisit un nombre au hasard, le joueur doit le deviner.
Le programme répond "plus grand" ou "plus petit". Plusieurs parties possibles.

Notions utilisées : while True, break, if/elif/else, input, isdigit, random, compteurs
"""

import random

print("🔢 LE NOMBRE MYSTÈRE")
print("=" * 30)

meilleur_score = None      # aucun record au début

while True:                                    # boucle des PARTIES
    # Choix de la difficulté
    niveau = input("\nDifficulté : (1) facile 1-50  (2) normal 1-100  (3) difficile 1-1000 : ")
    match niveau.strip():
        case "1":
            maximum, essais_max = 50, 10
        case "3":
            maximum, essais_max = 1000, 12
        case _:
            maximum, essais_max = 100, 8

    secret = random.randint(1, maximum)        # entier entre 1 et maximum inclus
    essais = 0
    print(f"J'ai choisi un nombre entre 1 et {maximum}. Tu as {essais_max} essais.")

    while essais < essais_max:                 # boucle des ESSAIS
        saisie = input(f"Essai {essais + 1}/{essais_max} : ").strip()

        if not saisie.isdigit():
            print("⚠️  Tape un nombre entier positif.")
            continue                           # ne compte pas comme un essai

        proposition = int(saisie)
        essais += 1

        if proposition < secret:
            print("📈 C'est plus grand !")
        elif proposition > secret:
            print("📉 C'est plus petit !")
        else:
            print(f"🎉 Bravo ! Trouvé en {essais} essai(s).")
            if meilleur_score is None or essais < meilleur_score:
                meilleur_score = essais
                print("🏆 Nouveau record !")
            break
    else:
        # else du while : exécuté si on n'a jamais fait break (= pas trouvé)
        print(f"💀 Perdu ! Le nombre était {secret}.")

    rejouer = input("\nRejouer ? (o/n) ").strip().lower()
    if rejouer != "o":
        break

print(f"\nMerci d'avoir joué ! Meilleur score : {meilleur_score if meilleur_score else '—'}")

# ---------------------------------------------------------------------------
# 💡 AMÉLIORATIONS POSSIBLES :
#   1. Dire "tu brûles 🔥" si l'écart est inférieur à 5.
#   2. Inverser les rôles : c'est l'ordinateur qui devine TON nombre (recherche dichotomique).
#   3. Sauvegarder le meilleur score dans un fichier (chapitre 14).
# ---------------------------------------------------------------------------
