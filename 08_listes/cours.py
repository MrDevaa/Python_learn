"""
CHAPITRE 08 — LES LISTES (list)
===============================

Ce que tu vas apprendre :
  1. Créer une liste et accéder à ses éléments
  2. Modifier une liste (elle est MUTABLE)
  3. Ajouter / supprimer des éléments
  4. Parcourir, chercher, trier
  5. Le slicing sur les listes
  6. Copier une liste (piège classique !)
  7. Les listes de listes (tableaux 2D)
  8. Les compréhensions de liste (introduction)
"""

# ---------------------------------------------------------------------------
# 1. CRÉER UNE LISTE
# ---------------------------------------------------------------------------
# Une liste est une collection ORDONNÉE d'éléments, entre crochets [ ].
courses = ["pain", "lait", "œufs", "fromage"]
notes = [12, 15.5, 9, 18]
melange = ["texte", 42, True, None, 3.14]     # possible, mais rare en pratique
vide = []

print(courses)
print(len(courses))         # 4 éléments

# Accès par index (comme pour les chaînes) :
print(courses[0])           # pain
print(courses[-1])          # fromage (dernier)

# Créer une liste à partir d'autre chose :
print(list("abc"))          # ['a', 'b', 'c']
print(list(range(5)))       # [0, 1, 2, 3, 4]
print([0] * 5)              # [0, 0, 0, 0, 0]


# ---------------------------------------------------------------------------
# 2. UNE LISTE EST MUTABLE (on peut la modifier)
# ---------------------------------------------------------------------------
# Contrairement aux chaînes, on peut changer un élément directement :
courses[1] = "lait d'avoine"
print(courses)


# ---------------------------------------------------------------------------
# 3. AJOUTER ET SUPPRIMER
# ---------------------------------------------------------------------------
fruits = ["pomme", "banane"]

fruits.append("cerise")             # ajoute À LA FIN
print(fruits)                       # ['pomme', 'banane', 'cerise']

fruits.insert(0, "kiwi")            # insère à l'index 0
print(fruits)                       # ['kiwi', 'pomme', 'banane', 'cerise']

fruits.extend(["mangue", "poire"])  # ajoute PLUSIEURS éléments (ou fruits += [...])
print(fruits)

fruits.remove("banane")             # supprime la 1ère occurrence de cette VALEUR
print(fruits)                       # ⚠️ ValueError si la valeur n'existe pas

dernier = fruits.pop()              # retire et RENVOIE le dernier élément
print("Retiré :", dernier, "->", fruits)

premier = fruits.pop(0)             # retire et renvoie l'élément à l'index 0
print("Retiré :", premier, "->", fruits)

del fruits[0]                       # supprime par index (sans renvoyer)
print(fruits)

fruits.clear()                      # vide la liste
print(fruits)                       # []


# ---------------------------------------------------------------------------
# 4. PARCOURIR, CHERCHER, TRIER
# ---------------------------------------------------------------------------
nombres = [5, 3, 8, 1, 9, 3]

# Parcourir
for n in nombres:
    print(n, end=" ")
print()

# Avec l'index
for i, n in enumerate(nombres):
    print(f"[{i}]={n}", end=" ")
print()

# Chercher
print(8 in nombres)            # True
print(nombres.index(8))        # 2  (position de la 1ère occurrence)
print(nombres.count(3))        # 2  (nombre d'occurrences)

# Statistiques intégrées
print("min :", min(nombres), "max :", max(nombres), "somme :", sum(nombres))
print("moyenne :", sum(nombres) / len(nombres))

# Trier
# sorted() renvoie une NOUVELLE liste triée (l'originale ne change pas)
print(sorted(nombres))                  # [1, 3, 3, 5, 8, 9]
print(sorted(nombres, reverse=True))    # ordre décroissant
print(nombres)                          # inchangée

# .sort() trie la liste SUR PLACE (et renvoie None !)
nombres.sort()
print(nombres)
# ⚠️ Piège : nombres = nombres.sort()  -> nombres vaut None !

# Trier selon un critère avec key=
mots = ["banane", "kiwi", "ananas", "fraise"]
print(sorted(mots, key=len))            # trie par longueur
print(sorted(mots, key=str.lower))      # tri alphabétique insensible à la casse

# Inverser
nombres.reverse()                       # sur place
print(nombres)
print(nombres[::-1])                    # nouvelle liste inversée


# ---------------------------------------------------------------------------
# 5. SLICING (comme les chaînes)
# ---------------------------------------------------------------------------
lettres = ["a", "b", "c", "d", "e", "f"]
print(lettres[1:4])       # ['b', 'c', 'd']
print(lettres[:3])        # 3 premiers
print(lettres[-2:])       # 2 derniers
print(lettres[::2])       # un sur deux

# On peut même remplacer une tranche :
lettres[0:2] = ["A", "B"]
print(lettres)


# ---------------------------------------------------------------------------
# 6. COPIER UNE LISTE : LE PIÈGE DE LA RÉFÉRENCE ⚠️
# ---------------------------------------------------------------------------
a = [1, 2, 3]
b = a              # b n'est PAS une copie : c'est la MÊME liste avec un autre nom !
b.append(4)
print("a =", a)    # [1, 2, 3, 4]  -> a a aussi changé !

# ✅ Pour faire une vraie copie :
a = [1, 2, 3]
c = a.copy()       # ou list(a) ou a[:]
c.append(4)
print("a =", a, "c =", c)   # a n'a pas bougé


# ---------------------------------------------------------------------------
# 7. LISTES DE LISTES (tableaux 2D)
# ---------------------------------------------------------------------------
grille = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
]
print(grille[1])        # [4, 5, 6]   -> la 2e ligne
print(grille[1][2])     # 6           -> ligne 1, colonne 2

for ligne in grille:
    for valeur in ligne:
        print(f"{valeur:>3}", end="")
    print()

# ⚠️ Pour créer une grille vide, n'écris PAS [[0] * 3] * 3 (les lignes seraient
#    la même liste !). Écris plutôt :
grille_vide = [[0] * 3 for _ in range(3)]
grille_vide[0][0] = "X"
print(grille_vide)      # seule la 1ère ligne change ✅


# ---------------------------------------------------------------------------
# 8. COMPRÉHENSIONS DE LISTE (aperçu, détaillé au chapitre 16)
# ---------------------------------------------------------------------------
# Une façon courte de construire une liste à partir d'une autre :
#   [expression for element in sequence if condition]
carres = [n ** 2 for n in range(1, 6)]
print(carres)                                  # [1, 4, 9, 16, 25]

pairs = [n for n in range(20) if n % 2 == 0]
print(pairs)

prenoms = ["alice", "bob", "chloé"]
print([p.capitalize() for p in prenoms])       # ['Alice', 'Bob', 'Chloé']

# Équivalent "long" de carres :
carres_long = []
for n in range(1, 6):
    carres_long.append(n ** 2)

# Déballage (unpacking) :
premier, *reste = [10, 20, 30, 40]
print(premier, reste)          # 10 [20, 30, 40]

print("Fin du chapitre 08 ✅")

# ---------------------------------------------------------------------------
# RÉSUMÉ
# ---------------------------------------------------------------------------
# - [a, b, c], accès lst[i], modifiable : lst[i] = x
# - append, insert, extend, remove, pop, del, clear
# - in, index, count, min, max, sum, len
# - sorted(lst) nouvelle liste / lst.sort() sur place ; key= pour le critère
# - b = a ne copie PAS : utilise a.copy()
# - [expr for x in seq if cond]
