"""
CHAPITRE 09 — TUPLES ET ENSEMBLES (set)
=======================================

Ce que tu vas apprendre :
  1. Les tuples : des listes NON modifiables
  2. Le déballage (unpacking) de tuples
  3. Quand utiliser un tuple plutôt qu'une liste
  4. Les ensembles (set) : collections sans doublons et sans ordre
  5. Les opérations d'ensembles (union, intersection, différence)
  6. frozenset
"""

# ---------------------------------------------------------------------------
# 1. LES TUPLES
# ---------------------------------------------------------------------------
# Un tuple est comme une liste, mais IMMUABLE (on ne peut pas le modifier).
# On l'écrit avec des parenthèses ( ).
point = (3, 5)
couleur_rgb = (255, 128, 0)
jours = ("lun", "mar", "mer", "jeu", "ven", "sam", "dim")

print(point[0])          # 3
print(jours[-1])         # dim
print(jours[1:3])        # ('mar', 'mer')  -> slicing ok
print(len(jours))        # 7
print("mer" in jours)    # True
print(jours.index("ven"), jours.count("lun"))   # seulement 2 méthodes : index et count

# ❌ point[0] = 10   -> TypeError: 'tuple' object does not support item assignment

# ⚠️ Un tuple à UN seul élément a besoin d'une virgule :
pas_un_tuple = (5)       # c'est juste le nombre 5
un_tuple = (5,)          # ✅ tuple
print(type(pas_un_tuple), type(un_tuple))

# Les parenthèses sont même facultatives :
coordonnees = 48.85, 2.35
print(coordonnees, type(coordonnees))

# Convertir
print(tuple([1, 2, 3]))      # liste -> tuple
print(list((1, 2, 3)))       # tuple -> liste


# ---------------------------------------------------------------------------
# 2. DÉBALLAGE (unpacking)
# ---------------------------------------------------------------------------
x, y = point
print(f"x={x}, y={y}")

r, g, b = couleur_rgb
print(f"Rouge={r} Vert={g} Bleu={b}")

# Avec * pour récupérer "le reste" :
premier, *milieu, dernier = jours
print(premier, milieu, dernier)

# C'est ce qui permet l'échange de variables a, b = b, a !
# Et c'est aussi ce qu'on fait dans : for i, valeur in enumerate(...)

# Une fonction peut renvoyer plusieurs valeurs -> en réalité un tuple :
def min_max(valeurs):
    return min(valeurs), max(valeurs)

mini, maxi = min_max([4, 8, 1, 9])
print(f"min={mini}, max={maxi}")


# ---------------------------------------------------------------------------
# 3. TUPLE OU LISTE ?
# ---------------------------------------------------------------------------
# - LISTE : une collection d'éléments du même genre, qui peut grandir/changer
#           (une liste de courses, des scores...)
# - TUPLE : un "enregistrement" de taille fixe, dont chaque position a un sens
#           (coordonnées (x, y), une date (jour, mois, an), une couleur (r, g, b))
# Avantages du tuple : protégé contre les modifications accidentelles,
# un peu plus rapide, et utilisable comme clé de dictionnaire (chapitre 10).
eleves = [("Alice", 15), ("Bob", 12), ("Chloé", 17)]     # liste de tuples
for nom, note in eleves:
    print(f"{nom} a eu {note}")


# ---------------------------------------------------------------------------
# 4. LES ENSEMBLES (set)
# ---------------------------------------------------------------------------
# Un set est une collection :
#   - SANS DOUBLONS
#   - SANS ORDRE (pas d'index : s[0] est impossible)
# On l'écrit avec des accolades { }.
langages = {"python", "java", "c", "python", "java"}
print(langages)                  # les doublons ont disparu (l'ordre peut varier)
print(len(langages))             # 3

# ⚠️ {} crée un DICTIONNAIRE vide, pas un set ! Pour un set vide : set()
vide = set()

# Astuce n°1 : supprimer les doublons d'une liste
nombres = [1, 2, 2, 3, 3, 3, 4]
uniques = list(set(nombres))
print(uniques)

# Ajouter / retirer
langages.add("rust")
langages.discard("c")            # retire sans erreur si absent
# langages.remove("go")          # ⚠️ KeyError si absent
print(langages)

# Test d'appartenance : TRÈS rapide avec un set (même avec des millions d'éléments)
print("python" in langages)


# ---------------------------------------------------------------------------
# 5. OPÉRATIONS D'ENSEMBLES (comme en maths)
# ---------------------------------------------------------------------------
club_foot = {"Alice", "Bob", "Chloé", "David"}
club_theatre = {"Chloé", "Emma", "Bob", "Farid"}

print("Union (dans au moins un club) :", club_foot | club_theatre)
print("Intersection (dans les deux)   :", club_foot & club_theatre)
print("Différence (foot seulement)    :", club_foot - club_theatre)
print("Diff. symétrique (un seul)     :", club_foot ^ club_theatre)

# Équivalents en méthodes : union(), intersection(), difference(), symmetric_difference()

# Inclusion
petits = {1, 2}
grands = {1, 2, 3, 4}
print(petits <= grands)          # True : petits est un sous-ensemble de grands
print(petits.isdisjoint({7, 8})) # True : aucun élément en commun

# Compréhension de set
lettres = {c for c in "abracadabra"}
print(sorted(lettres))           # sorted() renvoie une liste triée


# ---------------------------------------------------------------------------
# 6. frozenset : un set immuable
# ---------------------------------------------------------------------------
voyelles = frozenset("aeiouy")
print("e" in voyelles)
# voyelles.add("z")  -> AttributeError

print("Fin du chapitre 09 ✅")

# ---------------------------------------------------------------------------
# RÉSUMÉ
# ---------------------------------------------------------------------------
# - tuple (a, b) : ordonné, IMMUABLE, (x,) pour un seul élément
# - a, b = tuple  -> déballage ; *reste pour le reste
# - set {a, b} : sans doublons, sans ordre ; set() pour un set vide
# - | union, & intersection, - différence, ^ différence symétrique
