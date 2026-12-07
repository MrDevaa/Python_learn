"""
PROJET 03 — CALCULATRICE COMPLÈTE
=================================
Objectif : demander deux nombres et afficher le résultat de TOUTES les opérations.
Bonus : calculer un prix TTC, un pourboire et une conversion de durée.

Notions utilisées : opérateurs arithmétiques, //, %, **, round, comparaisons
"""

print("🧮 CALCULATRICE")
print("=" * 30)

n1 = float(input("Premier nombre  : "))
n2 = float(input("Deuxième nombre : "))

print()
print(n1, "+", n2, "=", n1 + n2)
print(n1, "-", n2, "=", n1 - n2)
print(n1, "×", n2, "=", n1 * n2)
print(n1, "^", n2, "=", n1 ** n2)

# On évite la division par zéro avec une expression conditionnelle
# (syntaxe : valeur_si_vrai if condition else valeur_si_faux — vue au chapitre 06)
print(n1, "÷", n2, "=", round(n1 / n2, 4) if n2 != 0 else "impossible (division par 0)")
print(n1, "//", n2, "=", n1 // n2 if n2 != 0 else "impossible")
print(n1, "%", n2, "=", n1 % n2 if n2 != 0 else "impossible")

print()
print("Le plus grand est :", max(n1, n2))
print("Les deux nombres sont égaux ?", n1 == n2)

# ---------------------------------------------------------------------------
# Partie 2 : calculs de la vie courante
# ---------------------------------------------------------------------------
print()
print("🛒 CALCUL DE PRIX")
print("=" * 30)
TVA = 0.20
prix_ht = float(input("Prix HT (€) : "))
prix_ttc = prix_ht * (1 + TVA)
print("Prix TTC :", round(prix_ttc, 2), "€")

pourboire = prix_ttc * 0.10
print("Avec 10% de pourboire :", round(prix_ttc + pourboire, 2), "€")

print()
print("⏱️ CONVERSION DE DURÉE")
print("=" * 30)
total = int(input("Durée en secondes : "))
heures = total // 3600
minutes = (total % 3600) // 60
secondes = total % 60
print(total, "s =", heures, "h", minutes, "min", secondes, "s")

# ---------------------------------------------------------------------------
# 💡 AMÉLIORATIONS POSSIBLES :
#   1. Ajouter le calcul d'une moyenne de 3 notes.
#   2. Calculer l'IMC : poids / taille ** 2.
#   3. Dire si le premier nombre est pair (n % 2 == 0).
# ---------------------------------------------------------------------------
