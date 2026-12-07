"""
PROJET 09 — SIMULATEUR DE LOTO
==============================
Règles : le joueur choisit 6 numéros DIFFÉRENTS entre 1 et 49.
Le programme tire 6 numéros gagnants. On compare avec les ensembles !

Notions utilisées : set (sans doublons, intersection), tuple (grille des gains), random.sample
"""

import random

# Tuple de tuples : (nombre de bons numéros, gain) -> ces valeurs ne doivent jamais changer
GAINS = (
    (6, "🎰 JACKPOT : 2 000 000 €"),
    (5, "💰 10 000 €"),
    (4, "💵 500 €"),
    (3, "🪙 10 €"),
)

print("🍀 LOTO — choisis 6 numéros différents entre 1 et 49")

grille = set()
while len(grille) < 6:
    saisie = input(f"Numéro {len(grille) + 1}/6 (ou 'a' pour aléatoire) : ").strip().lower()
    if saisie == "a":
        # complète la grille au hasard avec des numéros pas encore choisis
        restants = sorted(set(range(1, 50)) - grille)       # différence d'ensembles
        grille |= set(random.sample(restants, 6 - len(grille)))  # union
        break
    if not saisie.isdigit() or not 1 <= int(saisie) <= 49:
        print("  ⚠️  Un nombre entre 1 et 49 !")
        continue
    numero = int(saisie)
    if numero in grille:
        print("  ⚠️  Déjà choisi !")
        continue
    grille.add(numero)

tirage = set(random.sample(range(1, 50), 6))   # 6 numéros distincts
bons = grille & tirage                          # intersection : numéros en commun

print(f"\nTa grille   : {sorted(grille)}")
print(f"Tirage      : {sorted(tirage)}")
print(f"Bons numéros: {sorted(bons) if bons else 'aucun'} ({len(bons)})")

for nb_bons, gain in GAINS:                     # déballage de tuple
    if len(bons) == nb_bons:
        print(f"Résultat    : {gain}")
        break
else:
    print("Résultat    : 😢 Perdu, retente ta chance !")

# Bonus : combien de tirages faut-il pour avoir au moins 4 bons numéros avec cette grille ?
# (le jackpot prendrait des millions de tirages en moyenne !)
print("\n⏳ Simulation : combien de tirages pour avoir au moins 4 bons numéros ?")
tentatives = 0
while True:
    tentatives += 1
    if len(grille & set(random.sample(range(1, 50), 6))) >= 4:
        break
print(f"Il a fallu {tentatives} tirages (soit {tentatives / 104:.1f} ans à 2 tirages/semaine).")

# ---------------------------------------------------------------------------
# 💡 AMÉLIORATIONS POSSIBLES :
#   1. Ajouter un numéro "chance" entre 1 et 10.
#   2. Jouer plusieurs grilles d'un coup (une liste de sets).
#   3. Calculer le bilan financier sur 1000 tirages à 2,20 € la grille.
# ---------------------------------------------------------------------------
