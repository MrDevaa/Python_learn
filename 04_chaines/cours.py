"""
CHAPITRE 04 — LES CHAÎNES DE CARACTÈRES (str)
=============================================

Ce que tu vas apprendre :
  1. Créer, concaténer et répéter des chaînes
  2. Accéder aux caractères : index et slicing (découpage)
  3. Les méthodes utiles (upper, replace, split, strip, find...)
  4. Les f-strings : la meilleure façon de formater du texte
  5. L'immuabilité des chaînes
"""

# ---------------------------------------------------------------------------
# 1. CRÉER, CONCATÉNER, RÉPÉTER
# ---------------------------------------------------------------------------
prenom = "Ada"
nom = 'Lovelace'

# Concaténation avec + (uniquement entre chaînes !)
complet = prenom + " " + nom
print(complet)

# Répétition avec *
print("ha" * 3)          # hahaha
print("-" * 20)

# Longueur avec len()
print(len(complet))      # 12 (l'espace compte)

# ⚠️ "Age : " + 25  -> TypeError ! Il faut convertir : "Age : " + str(25)


# ---------------------------------------------------------------------------
# 2. INDEX ET SLICING
# ---------------------------------------------------------------------------
#   P   y   t   h   o   n
#   0   1   2   3   4   5      <- index positifs (on commence à 0 !)
#  -6  -5  -4  -3  -2  -1      <- index négatifs (en partant de la fin)
mot = "Python"
print(mot[0])      # P  (premier caractère)
print(mot[3])      # h
print(mot[-1])     # n  (dernier caractère)
print(mot[-2])     # o

# ⚠️ mot[10] -> IndexError: string index out of range

# Slicing : chaine[debut:fin:pas]   (fin est EXCLUE)
print(mot[0:3])    # Pyt    (index 0, 1, 2)
print(mot[2:])     # thon   (de 2 jusqu'à la fin)
print(mot[:4])     # Pyth   (du début jusqu'à 4 exclu)
print(mot[-3:])    # hon    (les 3 derniers)
print(mot[::2])    # Pto    (un caractère sur deux)
print(mot[::-1])   # nohtyP (astuce : inverser une chaîne !)


# ---------------------------------------------------------------------------
# 3. MÉTHODES DES CHAÎNES
# ---------------------------------------------------------------------------
# Une méthode est une fonction attachée à un objet : objet.methode()
texte = "  Bonjour le Monde  "

# Majuscules / minuscules
print(texte.upper())         # "  BONJOUR LE MONDE  "
print(texte.lower())         # "  bonjour le monde  "
print("hello world".title())       # Hello World
print("hello world".capitalize())  # Hello world
print("PyThOn".swapcase())         # pYtHoN

# Enlever les espaces au début/à la fin (TRÈS utilisé avec input())
print("[" + texte.strip() + "]")    # [Bonjour le Monde]
print("[" + texte.lstrip() + "]")   # à gauche seulement
print("[" + texte.rstrip() + "]")   # à droite seulement

# Rechercher
phrase = "le chat mange le poisson"
print(phrase.find("chat"))         # 3   (index de la 1ère occurrence, -1 si absent)
print(phrase.count("le"))          # 2
print(phrase.startswith("le"))     # True
print(phrase.endswith(".txt"))     # False
print("chat" in phrase)            # True  (le plus simple pour tester la présence)

# Remplacer
print(phrase.replace("chat", "chien"))

# Découper (split) et assembler (join) -> on obtient une LISTE (chapitre 08)
mots = phrase.split()              # coupe sur les espaces
print(mots)                        # ['le', 'chat', 'mange', 'le', 'poisson']
date = "07/12/2026"
print(date.split("/"))             # ['07', '12', '2026']
print("-".join(["07", "12", "2026"]))   # 07-12-2026

# Tester le contenu
print("12345".isdigit())     # True  -> que des chiffres
print("abc".isalpha())       # True  -> que des lettres
print("abc123".isalnum())    # True  -> lettres ou chiffres
print("   ".isspace())       # True
print("ABC".isupper(), "abc".islower())

# Aligner du texte
print("|" + "titre".center(20) + "|")
print("|" + "gauche".ljust(20) + "|")
print("|" + "droite".rjust(20) + "|")
print("7".zfill(3))          # 007

# Python 3.9+ : enlever un préfixe / suffixe
print("photo.jpg".removesuffix(".jpg"))     # photo
print("Mr. Dupont".removeprefix("Mr. "))   # Dupont


# ---------------------------------------------------------------------------
# 4. LES F-STRINGS (formatage moderne) ⭐
# ---------------------------------------------------------------------------
# On met un f devant la chaîne et des variables/expressions entre { }.
nom = "Alice"
age = 30
taille = 1.6789

print(f"Je m'appelle {nom} et j'ai {age} ans.")
print(f"Dans 5 ans, j'aurai {age + 5} ans.")            # expressions autorisées
print(f"Mon nom en majuscules : {nom.upper()}")

# Formatage des nombres avec  {valeur:format}
print(f"Taille : {taille:.2f} m")          # 2 décimales -> 1.68
print(f"Prix : {1234567.891:,.2f} €")      # séparateur de milliers -> 1,234,567.89
print(f"Réussite : {0.856:.1%}")           # pourcentage -> 85.6%
print(f"Numéro : {7:03d}")                 # complété avec des zéros -> 007

# Alignement :  <  gauche,  >  droite,  ^  centré
print(f"[{nom:<10}]")     # [Alice     ]
print(f"[{nom:>10}]")     # [     Alice]
print(f"[{nom:^10}]")     # [  Alice   ]
print(f"[{nom:*^11}]")    # [***Alice***]  avec un caractère de remplissage

# Débogage rapide (Python 3.8+) : {variable=} affiche le nom ET la valeur
print(f"{age=}")          # age=30

# Les anciennes méthodes (que tu croiseras dans du vieux code) :
print("Bonjour %s, tu as %d ans" % (nom, age))          # style C, ancien
print("Bonjour {}, tu as {} ans".format(nom, age))      # .format()


# ---------------------------------------------------------------------------
# 5. LES CHAÎNES SONT IMMUABLES
# ---------------------------------------------------------------------------
# On ne peut PAS modifier une chaîne "sur place" :
#   mot[0] = "J"   -> TypeError: 'str' object does not support item assignment
# Les méthodes renvoient une NOUVELLE chaîne, il faut la récupérer :
mot = "python"
mot.upper()              # ne change rien à mot !
print(mot)               # python
mot = mot.upper()        # ✅ on réaffecte
print(mot)               # PYTHON

# Pour "modifier" une lettre, on reconstruit :
mot = "Jython"
mot = "P" + mot[1:]
print(mot)               # Python

# Chaînes brutes (raw) : les \ ne sont pas interprétés (utile pour les chemins Windows)
print(r"C:\nouveau\dossier")

print("Fin du chapitre 04 ✅")

# ---------------------------------------------------------------------------
# RÉSUMÉ
# ---------------------------------------------------------------------------
# - + concatène, * répète, len() donne la longueur
# - s[i] un caractère, s[debut:fin:pas] une tranche, s[::-1] inverse
# - méthodes : upper lower strip replace split join find count startswith...
# - f"...{variable:format}..." pour formater
# - les chaînes sont immuables : s = s.upper()
