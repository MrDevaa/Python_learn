"""
PROJET 02 — CONVERTISSEUR DE TEMPÉRATURES
=========================================
Objectif : convertir une température des degrés Celsius vers Fahrenheit et Kelvin.

Notions utilisées : variables, float, calculs, round(), conversion str/float, input()

Formules :
    Fahrenheit = Celsius × 9/5 + 32
    Kelvin     = Celsius + 273.15
"""

# Constantes (en majuscules car elles ne changent jamais)
ZERO_ABSOLU = 273.15

print("🌡️  Convertisseur de températures")
print("-" * 32)

# input() permet de demander une valeur à l'utilisateur (on le détaille au chapitre 05).
# ⚠️ input() renvoie TOUJOURS du texte (str) : il faut le convertir en float !
texte = input("Température en °C : ")
celsius = float(texte)

fahrenheit = celsius * 9 / 5 + 32
kelvin = celsius + ZERO_ABSOLU

print()
print("Celsius    :", round(celsius, 2), "°C")
print("Fahrenheit :", round(fahrenheit, 2), "°F")
print("Kelvin     :", round(kelvin, 2), "K")

# Un booléen calculé à partir d'une comparaison (on verra les conditions au chapitre 06)
gele = celsius <= 0
print("L'eau gèle ?", gele)

# ---------------------------------------------------------------------------
# 💡 AMÉLIORATIONS POSSIBLES :
#   1. Faire la conversion inverse (°F -> °C).
#   2. Convertir aussi des km en miles (1 km = 0.621371 mile).
#   3. Afficher le type de chaque variable avec type().
# ---------------------------------------------------------------------------
