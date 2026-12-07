"""
CHAPITRE 03 — LES OPÉRATEURS
============================

Ce que tu vas apprendre :
  1. Les opérateurs arithmétiques (+ - * / // % **)
  2. La priorité des opérations
  3. Les opérateurs d'affectation composée (+=, -=, ...)
  4. Les opérateurs de comparaison (==, !=, <, >, ...)
  5. Les opérateurs logiques (and, or, not)
  6. Les opérateurs d'appartenance (in) et d'identité (is)
"""

# ---------------------------------------------------------------------------
# 1. OPÉRATEURS ARITHMÉTIQUES
# ---------------------------------------------------------------------------
a = 17
b = 5

print("Addition       a + b  =", a + b)    # 22
print("Soustraction   a - b  =", a - b)    # 12
print("Multiplication a * b  =", a * b)    # 85
print("Division       a / b  =", a / b)    # 3.4  -> renvoie TOUJOURS un float
print("Div. entière   a // b =", a // b)   # 3    -> quotient sans la virgule
print("Modulo         a % b  =", a % b)    # 2    -> le RESTE de la division
print("Puissance      a ** b =", a ** b)   # 1419857

# Le modulo % est super utile :
#   - savoir si un nombre est pair :  n % 2 == 0
#   - récupérer le dernier chiffre :  n % 10
#   - faire "tourner" un compteur :   (i + 1) % 7  (jours de la semaine)
print("17 est pair ?", 17 % 2 == 0)
print("Dernier chiffre de 1234 :", 1234 % 10)

# Convertir des secondes en minutes + secondes avec // et % :
total_secondes = 135
minutes = total_secondes // 60
secondes = total_secondes % 60
print(total_secondes, "s =", minutes, "min", secondes, "s")

# divmod() fait les deux d'un coup :
print(divmod(135, 60))   # (2, 15)

# int + float donne un float :
print(3 + 2.0)           # 5.0

# ⚠️ Les float ne sont pas toujours exacts (c'est pareil dans tous les langages) :
print(0.1 + 0.2)         # 0.30000000000000004
print(round(0.1 + 0.2, 2))  # 0.3

# ⚠️ Division par zéro -> ZeroDivisionError
# print(10 / 0)

# Fonctions mathématiques intégrées :
print(abs(-7))            # 7   valeur absolue
print(max(3, 9, 1))       # 9
print(min(3, 9, 1))       # 1
print(pow(2, 10))         # 1024


# ---------------------------------------------------------------------------
# 2. PRIORITÉ DES OPÉRATIONS (comme en maths)
# ---------------------------------------------------------------------------
# 1) ( )   2) **   3) * / // %   4) + -
print(2 + 3 * 4)        # 14  (et pas 20)
print((2 + 3) * 4)      # 20
print(2 ** 3 ** 2)      # 512 -> ** se lit de droite à gauche : 2 ** 9
# 👉 Dans le doute, mets des parenthèses : c'est plus lisible.


# ---------------------------------------------------------------------------
# 3. AFFECTATION COMPOSÉE
# ---------------------------------------------------------------------------
score = 10
score += 5      # équivaut à score = score + 5   -> 15
score -= 3      # score = score - 3              -> 12
score *= 2      # score = score * 2              -> 24
score /= 4      # score = score / 4              -> 6.0
score //= 2     # -> 3.0
score **= 2     # -> 9.0
score %= 5      # -> 4.0
print("Score final :", score)

# Ça marche aussi avec le texte :
mot = "Py"
mot += "thon"
print(mot)        # Python


# ---------------------------------------------------------------------------
# 4. OPÉRATEURS DE COMPARAISON -> renvoient toujours True ou False
# ---------------------------------------------------------------------------
x = 10
print(x == 10)    # égal à               True
print(x != 10)    # différent de         False
print(x > 5)      # strictement plus grand
print(x < 5)      # strictement plus petit
print(x >= 10)    # plus grand ou égal
print(x <= 9)     # plus petit ou égal

# ⚠️ Ne confonds pas  =  (affectation)  et  ==  (comparaison) !

# Comparaisons enchaînées (spécialité Python) :
age = 25
print(18 <= age < 65)      # True : age est entre 18 (inclus) et 65 (exclu)

# On peut comparer du texte (ordre alphabétique, majuscules avant minuscules) :
print("pomme" < "poire")   # True car 'm' < 'r'
print("Zoo" < "abri")      # True car les majuscules passent avant


# ---------------------------------------------------------------------------
# 5. OPÉRATEURS LOGIQUES : and, or, not
# ---------------------------------------------------------------------------
# and : vrai si LES DEUX sont vrais
# or  : vrai si AU MOINS UN est vrai
# not : inverse (True <-> False)
a_un_billet = True
a_une_piece_identite = False

print("Peut embarquer ?", a_un_billet and a_une_piece_identite)   # False
print("A au moins un document ?", a_un_billet or a_une_piece_identite)  # True
print("N'a pas de pièce d'identité ?", not a_une_piece_identite)  # True

# Table de vérité :
#   A      B      A and B   A or B
#   True   True   True      True
#   True   False  False     True
#   False  True   False     True
#   False  False  False     False

# Priorité : not > and > or. Mets des parenthèses pour être clair :
temperature = 22
soleil = True
print("Pique-nique ?", (temperature > 20 and soleil) or temperature > 30)

# Court-circuit : Python s'arrête dès qu'il connaît le résultat.
# "or" renvoie la première valeur "vraie" -> pratique pour une valeur par défaut :
pseudo = ""
affichage = pseudo or "Anonyme"
print("Bienvenue", affichage)


# ---------------------------------------------------------------------------
# 6. APPARTENANCE (in) ET IDENTITÉ (is)
# ---------------------------------------------------------------------------
print("y" in "Python")          # True : la lettre est dans le mot
print("java" not in "python")   # True

# "is" vérifie si c'est le MÊME objet en mémoire (pas juste la même valeur).
# On l'utilise surtout pour comparer à None :
resultat = None
print(resultat is None)         # ✅ la bonne façon
print(resultat is not None)

print("Fin du chapitre 03 ✅")

# ---------------------------------------------------------------------------
# RÉSUMÉ
# ---------------------------------------------------------------------------
# - Arithmétique : + - * / // % **   (/ donne toujours un float)
# - Affectation composée : += -= *= /= ...
# - Comparaison : == != < > <= >=  -> True/False
# - Logique : and, or, not
# - in / not in pour l'appartenance, is None pour tester None
