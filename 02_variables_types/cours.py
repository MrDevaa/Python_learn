"""
CHAPITRE 02 — VARIABLES ET TYPES DE DONNÉES
===========================================

Ce que tu vas apprendre :
  1. Créer et modifier des variables
  2. Les règles de nommage
  3. Les types de base : int, float, str, bool, None
  4. Connaître le type d'une valeur : type()
  5. Convertir d'un type à un autre : int(), float(), str(), bool()
"""

# ---------------------------------------------------------------------------
# 1. QU'EST-CE QU'UNE VARIABLE ?
# ---------------------------------------------------------------------------
# Une variable est une "étiquette" qu'on colle sur une valeur pour la retrouver.
# On crée une variable avec le signe = (qui veut dire "affecter", PAS "égal").

prenom = "Alice"       # la variable prenom contient le texte "Alice"
age = 25               # la variable age contient le nombre 25

print(prenom)
print(age)
print(prenom, "a", age, "ans")

# Une variable peut changer de valeur (d'où son nom !) :
age = 26
print("Après son anniversaire :", age)

# On peut utiliser l'ancienne valeur pour calculer la nouvelle :
age = age + 1
print("L'année suivante :", age)

# Affectation multiple :
x, y, z = 1, 2, 3
print(x, y, z)

# Même valeur pour plusieurs variables :
a = b = c = 0
print(a, b, c)

# Échanger deux variables (très pratique en Python !) :
x, y = y, x
print("Après échange : x =", x, "y =", y)


# ---------------------------------------------------------------------------
# 2. RÈGLES DE NOMMAGE
# ---------------------------------------------------------------------------
# ✅ Autorisé : lettres, chiffres, underscore _  (ex: score_joueur1)
# ❌ Interdit : commencer par un chiffre (1joueur), espaces, tirets (mon-nom)
# ❌ Interdit : les mots réservés (if, for, class, def, True, None...)
#
# Convention Python (PEP 8) : "snake_case" -> tout en minuscules avec des _
#     nombre_de_vies = 3        ✅
#     NombreDeVies = 3          (fonctionne mais réservé aux classes)
#
# Les CONSTANTES (valeurs qui ne doivent pas changer) s'écrivent en MAJUSCULES :
VITESSE_LUMIERE = 299_792_458   # le _ dans un nombre sert juste à la lisibilité
print("Vitesse de la lumière :", VITESSE_LUMIERE, "m/s")

# Choisis des noms CLAIRS : prix_total est mieux que pt ou x.


# ---------------------------------------------------------------------------
# 3. LES TYPES DE BASE
# ---------------------------------------------------------------------------
# Chaque valeur a un TYPE qui définit ce qu'on peut faire avec.

# int (integer) : nombres entiers, positifs ou négatifs, sans limite de taille
nb_eleves = 30
temperature = -5
gros_nombre = 10 ** 30          # Python gère les très grands entiers

# float : nombres à virgule (on utilise un POINT, pas une virgule !)
prix = 19.99
pi = 3.14159
scientifique = 1.5e3            # = 1500.0 (notation scientifique)

# str (string) : texte, entre guillemets
message = "Bonjour"
vide = ""                       # une chaîne vide est aussi une str

# bool (booléen) : seulement deux valeurs, True (vrai) ou False (faux)
est_connecte = True
a_gagne = False

# None : représente "rien", "aucune valeur" (type NoneType)
resultat = None

# type() renvoie le type d'une valeur :
print(type(nb_eleves))      # <class 'int'>
print(type(prix))           # <class 'float'>
print(type(message))        # <class 'str'>
print(type(est_connecte))   # <class 'bool'>
print(type(resultat))       # <class 'NoneType'>

# isinstance() vérifie si une valeur est d'un certain type :
print(isinstance(42, int))       # True
print(isinstance("42", int))     # False

# ⚠️ Python est à TYPAGE DYNAMIQUE : une variable peut changer de type.
truc = 10
truc = "maintenant je suis du texte"
print(truc, type(truc))
# C'est permis, mais évite de le faire : ça rend le code confus.


# ---------------------------------------------------------------------------
# 4. CONVERSIONS DE TYPES (casting)
# ---------------------------------------------------------------------------
# str -> int / float
texte_age = "30"
vrai_age = int(texte_age)        # 30 (un nombre maintenant)
print(vrai_age + 5)              # 35

texte_prix = "4.50"
vrai_prix = float(texte_prix)    # 4.5
print(vrai_prix * 2)             # 9.0

# nombre -> str
nombre = 7
print("Le nombre est " + str(nombre))   # on ne peut coller (+) que du texte avec du texte

# float -> int : coupe la partie décimale (ne l'arrondit PAS)
print(int(9.99))       # 9
print(round(9.99))     # 10  -> pour arrondir, utilise round()
print(round(3.14159, 2))  # 3.14  -> arrondi à 2 décimales

# Vers bool : 0, 0.0, "" (vide) et None valent False. Tout le reste vaut True.
print(bool(0), bool(1), bool(""), bool("salut"), bool(None))

# ⚠️ Conversion impossible -> erreur ValueError :
# int("bonjour")  -> ValueError: invalid literal for int() with base 10: 'bonjour'
# On apprendra à gérer ces erreurs au chapitre 15.


# ---------------------------------------------------------------------------
# 5. BONUS : LES ANNOTATIONS DE TYPE (type hints)
# ---------------------------------------------------------------------------
# En Python moderne, on peut INDIQUER le type attendu. Python ne vérifie pas,
# mais ça aide à la lecture et les éditeurs (VS Code) s'en servent pour t'aider.
ville: str = "Lyon"
habitants: int = 520_000
superficie: float = 47.87
print(ville, habitants, superficie)

print("Fin du chapitre 02 ✅")

# ---------------------------------------------------------------------------
# RÉSUMÉ
# ---------------------------------------------------------------------------
# - nom = valeur  crée/modifie une variable
# - noms en snake_case, constantes en MAJUSCULES
# - types : int, float, str, bool, None   -> type(x) pour vérifier
# - conversions : int(), float(), str(), bool(), round()
