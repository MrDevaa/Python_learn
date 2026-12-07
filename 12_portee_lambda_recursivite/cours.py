"""
CHAPITRE 12 — PORTÉE DES VARIABLES, LAMBDA ET RÉCURSIVITÉ
=========================================================

Ce que tu vas apprendre :
  1. La portée (scope) : variables locales et globales (règle LEGB)
  2. global et nonlocal
  3. Les fonctions lambda (fonctions anonymes)
  4. map(), filter(), sorted(key=...), min/max(key=...)
  5. Les fonctions imbriquées et les closures
  6. La récursivité
"""

# ---------------------------------------------------------------------------
# 1. PORTÉE : OÙ UNE VARIABLE EXISTE-T-ELLE ?
# ---------------------------------------------------------------------------
# Une variable créée DANS une fonction est LOCALE : elle n'existe que dans la fonction.
# Une variable créée en dehors de toute fonction est GLOBALE.

message = "Je suis globale"

def ma_fonction():
    local = "Je suis locale"
    print(local)
    print(message)          # ✅ on peut LIRE une variable globale

ma_fonction()
# print(local)              # ❌ NameError : local n'existe pas ici

# Une variable locale peut "cacher" une globale du même nom :
x = 10
def changer():
    x = 99                  # c'est une NOUVELLE variable locale, la globale ne change pas
    print("dans la fonction :", x)
changer()
print("en dehors :", x)     # 10

# Règle LEGB : Python cherche un nom dans cet ordre :
#   L - Local       (la fonction actuelle)
#   E - Enclosing   (la fonction qui l'entoure, si imbriquée)
#   G - Global      (le fichier)
#   B - Built-in    (les noms intégrés : print, len, ...)


# ---------------------------------------------------------------------------
# 2. global ET nonlocal
# ---------------------------------------------------------------------------
compteur = 0

def incrementer():
    global compteur         # "je veux modifier la variable GLOBALE compteur"
    compteur += 1

incrementer()
incrementer()
print("compteur =", compteur)   # 2

# ⚠️ global est à éviter : il rend le code difficile à suivre.
# ✅ Préfère passer la valeur en paramètre et la renvoyer :
def incrementer_propre(valeur):
    return valeur + 1

compteur = incrementer_propre(compteur)

# nonlocal : modifier une variable de la fonction ENGLOBANTE
def exterieure():
    total = 0
    def interieure():
        nonlocal total
        total += 5
    interieure()
    interieure()
    return total

print("total =", exterieure())  # 10


# ---------------------------------------------------------------------------
# 3. LES FONCTIONS LAMBDA
# ---------------------------------------------------------------------------
# lambda paramètres: expression
# C'est une petite fonction anonyme, en UNE seule expression (pas de bloc, pas de return).
carre = lambda x: x ** 2
print(carre(6))                 # 36
# équivaut à :
# def carre(x):
#     return x ** 2

addition = lambda a, b: a + b
print(addition(3, 4))

# Les lambdas sont surtout utiles comme ARGUMENT d'une autre fonction (voir ci-dessous).
# Si tu dois donner un nom à ta lambda, utilise plutôt def.


# ---------------------------------------------------------------------------
# 4. sorted / min / max AVEC key, map ET filter
# ---------------------------------------------------------------------------
eleves = [
    {"nom": "Alice", "note": 15, "age": 17},
    {"nom": "Bob", "note": 12, "age": 18},
    {"nom": "Chloé", "note": 18, "age": 16},
]

# key= reçoit une fonction qui dit "selon QUOI trier/comparer"
par_note = sorted(eleves, key=lambda e: e["note"], reverse=True)
print([e["nom"] for e in par_note])               # ['Chloé', 'Alice', 'Bob']

plus_jeune = min(eleves, key=lambda e: e["age"])
print("Plus jeune :", plus_jeune["nom"])

# Trier selon plusieurs critères : renvoyer un tuple
mots = ["kiwi", "pomme", "fig", "abricot", "noix"]
print(sorted(mots, key=lambda m: (len(m), m)))    # par longueur, puis alphabétique

# map(fonction, sequence) : applique la fonction à chaque élément
nombres = [1, 2, 3, 4, 5]
print(list(map(lambda n: n * 10, nombres)))       # [10, 20, 30, 40, 50]
print(list(map(str.upper, ["a", "b"])))           # ['A', 'B']

# filter(fonction, sequence) : garde les éléments pour lesquels la fonction renvoie True
print(list(filter(lambda n: n % 2 == 0, nombres)))   # [2, 4]

# 👉 En Python, on préfère souvent les compréhensions, plus lisibles :
print([n * 10 for n in nombres])
print([n for n in nombres if n % 2 == 0])

# any() / all() : au moins un / tous
print(any(e["note"] > 17 for e in eleves))   # True
print(all(e["age"] >= 16 for e in eleves))   # True


# ---------------------------------------------------------------------------
# 5. FONCTIONS IMBRIQUÉES ET CLOSURES
# ---------------------------------------------------------------------------
# Une fonction peut créer et RENVOYER une autre fonction.
# La fonction renvoyée "se souvient" des variables de sa fonction parente : c'est une closure.
def creer_multiplicateur(facteur):
    def multiplier(x):
        return x * facteur        # facteur vient de la fonction englobante
    return multiplier

double = creer_multiplicateur(2)
triple = creer_multiplicateur(3)
print(double(10), triple(10))     # 20 30

# Exemple concret : un compteur qui garde son état
def creer_compteur():
    nb = 0
    def compter():
        nonlocal nb
        nb += 1
        return nb
    return compter

clic = creer_compteur()
clic(); clic()
print("Nombre de clics :", clic())   # 3

# Les DÉCORATEURS sont basés sur ce principe : une fonction qui "enveloppe" une autre.
def annoncer(fonction):
    def enveloppe(*args, **kwargs):
        print(f"▶ Appel de {fonction.__name__}{args}")
        resultat = fonction(*args, **kwargs)
        print(f"◀ Résultat : {resultat}")
        return resultat
    return enveloppe

@annoncer                     # équivaut à : addition_lente = annoncer(addition_lente)
def addition_lente(a, b):
    return a + b

addition_lente(2, 3)


# ---------------------------------------------------------------------------
# 6. LA RÉCURSIVITÉ
# ---------------------------------------------------------------------------
# Une fonction RÉCURSIVE est une fonction qui s'appelle elle-même.
# Elle a TOUJOURS besoin :
#   1) d'un CAS DE BASE qui arrête la récursion
#   2) d'un appel récursif qui se RAPPROCHE du cas de base
#
# Exemple : la factorielle  n! = n × (n-1)!   et   0! = 1
def factorielle(n):
    if n <= 1:                # cas de base
        return 1
    return n * factorielle(n - 1)   # appel récursif

print("5! =", factorielle(5))   # 5 × 4 × 3 × 2 × 1 = 120
# Déroulement :
#   factorielle(5) = 5 * factorielle(4)
#                  = 5 * 4 * factorielle(3)
#                  = 5 * 4 * 3 * factorielle(2)
#                  = 5 * 4 * 3 * 2 * factorielle(1)
#                  = 5 * 4 * 3 * 2 * 1 = 120

# Compte à rebours récursif
def rebours(n):
    if n == 0:
        print("🚀")
        return
    print(n, end=" ")
    rebours(n - 1)

rebours(5)

# Somme des chiffres d'un nombre
def somme_chiffres(n):
    if n < 10:
        return n
    return n % 10 + somme_chiffres(n // 10)

print("Somme des chiffres de 2026 :", somme_chiffres(2026))   # 10

# Parcourir une structure imbriquée (là où la récursivité brille !)
def aplatir(liste):
    resultat = []
    for element in liste:
        if isinstance(element, list):
            resultat.extend(aplatir(element))   # on "descend" dans la sous-liste
        else:
            resultat.append(element)
    return resultat

print(aplatir([1, [2, [3, 4]], [5, [6, [7]]]]))   # [1, 2, 3, 4, 5, 6, 7]

# ⚠️ Python limite la profondeur de récursion (~1000 appels) -> RecursionError.
#    Pour les grands calculs, une boucle est souvent préférable.
# Astuce : mémoriser les résultats déjà calculés avec functools.cache
from functools import cache

@cache
def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

print("fibonacci(80) =", fibonacci(80))   # instantané grâce au cache

print("Fin du chapitre 12 ✅")

# ---------------------------------------------------------------------------
# RÉSUMÉ
# ---------------------------------------------------------------------------
# - variables locales vs globales, règle LEGB ; évite global
# - lambda x: expression  -> idéal pour key=, map, filter
# - sorted/min/max(..., key=fonction)
# - closure : une fonction interne qui se souvient de son environnement
# - récursivité : cas de base + appel qui se rapproche du cas de base
