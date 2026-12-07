"""
CHAPITRE 16 — COMPRÉHENSIONS, ITÉRATEURS ET GÉNÉRATEURS
=======================================================

Ce que tu vas apprendre :
  1. Les compréhensions de liste en détail (avec if, if/else, imbriquées)
  2. Les compréhensions de dict et de set
  3. Les itérables et les itérateurs (iter, next)
  4. Les générateurs : yield
  5. Les expressions génératrices (économes en mémoire)
  6. Les outils : enumerate, zip, any, all, sum, itertools
"""

# ---------------------------------------------------------------------------
# 1. COMPRÉHENSIONS DE LISTE
# ---------------------------------------------------------------------------
# Forme générale :   [EXPRESSION  for ELEMENT in ITERABLE  if CONDITION]
#
# Elles remplacent ce motif très courant :
#   resultat = []
#   for element in iterable:
#       if condition:
#           resultat.append(expression)

nombres = list(range(1, 11))

carres = [n ** 2 for n in nombres]
print("Carrés :", carres)

pairs = [n for n in nombres if n % 2 == 0]
print("Pairs :", pairs)

# if/else dans l'EXPRESSION (attention : la place change !)
#   [A if cond else B for x in ...]   -> transforme chaque élément
#   [x for x in ... if cond]           -> filtre
parite = ["pair" if n % 2 == 0 else "impair" for n in range(5)]
print(parite)

# Sur des chaînes
mots = ["  Python ", "est", " GÉNIAL  "]
propres = [m.strip().lower() for m in mots]
print(propres)

# Plusieurs for (boucles imbriquées) : se lit de gauche à droite
paires = [(x, y) for x in range(1, 4) for y in "ab"]
print(paires)            # [(1, 'a'), (1, 'b'), (2, 'a'), ...]

# Aplatir une liste de listes
matrice = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
plate = [valeur for ligne in matrice for valeur in ligne]
print(plate)

# Compréhension DANS une compréhension : transposer une matrice
transposee = [[ligne[i] for ligne in matrice] for i in range(3)]
print(transposee)        # [[1, 4, 7], [2, 5, 8], [3, 6, 9]]

# ⚠️ Lisibilité d'abord ! Si une compréhension dépasse une ligne ou devient
#    difficile à lire, écris une boucle for classique.


# ---------------------------------------------------------------------------
# 2. COMPRÉHENSIONS DE DICT ET DE SET
# ---------------------------------------------------------------------------
prenoms = ["alice", "bob", "chloé", "alice"]

longueurs = {p: len(p) for p in prenoms}          # dict
print(longueurs)

initiales = {p[0].upper() for p in prenoms}        # set (sans doublons)
print(sorted(initiales))

prix = {"pomme": 0.5, "melon": 3.0, "cerise": 6.0}
chers = {fruit: p for fruit, p in prix.items() if p > 1}
print(chers)


# ---------------------------------------------------------------------------
# 3. ITÉRABLES ET ITÉRATEURS
# ---------------------------------------------------------------------------
# ITÉRABLE : tout ce qu'on peut parcourir avec for (list, str, dict, set, range, fichier...)
# ITÉRATEUR : un objet qui donne les éléments UN PAR UN avec next(), et qui se "vide".
#
# En coulisses, "for x in liste" fait :
#   it = iter(liste)
#   while True:
#       try: x = next(it)
#       except StopIteration: break
couleurs = ["rouge", "vert", "bleu"]
it = iter(couleurs)
print(next(it))       # rouge
print(next(it))       # vert
print(next(it))       # bleu
# next(it)            # -> StopIteration : l'itérateur est épuisé
print(next(it, "fini"))   # valeur par défaut au lieu de l'erreur


# ---------------------------------------------------------------------------
# 4. LES GÉNÉRATEURS : yield
# ---------------------------------------------------------------------------
# Une fonction qui contient "yield" devient un GÉNÉRATEUR :
# au lieu de tout calculer et tout renvoyer d'un coup (return une liste),
# elle PRODUIT les valeurs une par une, À LA DEMANDE, et se met en pause entre deux.

def compte_a_rebours(n):
    print("  (démarrage du générateur)")
    while n > 0:
        yield n           # "donne" n et se met en pause ici
        n -= 1
    print("  (fin du générateur)")

gen = compte_a_rebours(3)
print(gen)                # <generator object ...> : rien n'est encore calculé !
for valeur in gen:
    print("Reçu :", valeur)

# Avantage n°1 : la MÉMOIRE. Une liste d'un milliard d'éléments ne tient pas en mémoire,
# un générateur qui les produit un par un, si.
def nombres_pairs_infinis():
    n = 0
    while True:           # infini, mais pas de problème : on calcule à la demande
        yield n
        n += 2

gen = nombres_pairs_infinis()
print([next(gen) for _ in range(5)])     # [0, 2, 4, 6, 8]

# Avantage n°2 : construire des "pipelines" de traitement
def fibonacci():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

def premiers(iterable, n):
    """Renvoie les n premiers éléments d'un itérable."""
    for i, valeur in enumerate(iterable):
        if i >= n:
            return
        yield valeur

print(list(premiers(fibonacci(), 12)))

# yield from : déléguer à un autre itérable
def tout_parcourir(*listes):
    for l in listes:
        yield from l

print(list(tout_parcourir([1, 2], (3, 4), "ab")))

# ⚠️ Un générateur ne se parcourt qu'UNE SEULE FOIS :
g = (x for x in range(3))
print(list(g))   # [0, 1, 2]
print(list(g))   # []  -> déjà épuisé


# ---------------------------------------------------------------------------
# 5. EXPRESSIONS GÉNÉRATRICES
# ---------------------------------------------------------------------------
# Comme une compréhension de liste, mais avec des PARENTHÈSES -> générateur paresseux.
import sys

liste = [n ** 2 for n in range(1_000_000)]
generateur = (n ** 2 for n in range(1_000_000))
print(f"Taille liste      : {sys.getsizeof(liste):>10,} octets")
print(f"Taille générateur : {sys.getsizeof(generateur):>10,} octets")

# Parfait pour sum, max, min, any, all (pas besoin de doubles parenthèses) :
print(sum(n ** 2 for n in range(1_000_000)))
print(any(n > 999_998 for n in range(1_000_000)))   # s'arrête dès qu'il trouve


# ---------------------------------------------------------------------------
# 6. OUTILS UTILES POUR ITÉRER
# ---------------------------------------------------------------------------
noms = ["Alice", "Bob", "Chloé"]
ages = [30, 25, 28]
villes = ["Paris", "Lyon", "Nice"]

for i, nom in enumerate(noms, start=1):
    print(i, nom)

for nom, age, ville in zip(noms, ages, villes):
    print(f"{nom} ({age} ans) - {ville}")

# zip(strict=True) (Python 3.10+) : erreur si les longueurs diffèrent
# list(zip([1, 2], [3], strict=True))  -> ValueError

print(list(reversed(noms)))
print(all(a >= 18 for a in ages), any(v == "Nice" for v in villes))

import itertools
print(list(itertools.islice(fibonacci(), 5, 10)))          # tranche d'un générateur
print(list(itertools.accumulate([1, 2, 3, 4])))            # cumuls : [1, 3, 6, 10]
for cle, groupe in itertools.groupby(sorted(["ane", "abeille", "bison", "chat", "castor"]), key=lambda m: m[0]):
    print(cle, list(groupe))
print(list(itertools.pairwise([1, 4, 9, 16])))             # (Python 3.10+) paires consécutives
print(list(itertools.batched("ABCDEFG", 3)))               # (Python 3.12+) paquets de 3

print("Fin du chapitre 16 ✅")

# ---------------------------------------------------------------------------
# RÉSUMÉ
# ---------------------------------------------------------------------------
# - [expr for x in it if cond]   {k: v for ...}   {x for ...}
# - [A if c else B for x in it]  -> transformer ;  [x for x in it if c] -> filtrer
# - iter() / next() : le mécanisme derrière for
# - yield : fonction génératrice, valeurs produites à la demande
# - (expr for x in it) : expression génératrice, économe en mémoire
