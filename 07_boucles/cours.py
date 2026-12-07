"""
CHAPITRE 07 — LES BOUCLES
=========================

Ce que tu vas apprendre :
  1. La boucle while (tant que...)
  2. La boucle for (pour chaque...)
  3. range() pour générer des suites de nombres
  4. break, continue et else sur les boucles
  5. Les boucles imbriquées
  6. enumerate() et zip()
  7. Les motifs classiques : compteur, accumulateur, recherche
"""

# ---------------------------------------------------------------------------
# 1. LA BOUCLE while : RÉPÉTER TANT QU'UNE CONDITION EST VRAIE
# ---------------------------------------------------------------------------
compteur = 1
while compteur <= 5:
    print(f"Tour n°{compteur}")
    compteur += 1          # ⚠️ sans cette ligne -> boucle INFINIE (Ctrl+C pour arrêter)
print("Fin du while")

# Le while est idéal quand on ne sait pas à l'avance combien de tours il faudra :
argent = 100
annees = 0
while argent < 200:
    argent *= 1.05         # +5% par an
    annees += 1
print(f"Il faut {annees} ans pour doubler 100 € à 5% par an.")


# ---------------------------------------------------------------------------
# 2. LA BOUCLE for : PARCOURIR UNE SÉQUENCE
# ---------------------------------------------------------------------------
# for variable in sequence:   -> la variable prend chaque valeur à tour de rôle
for lettre in "Python":
    print(lettre, end=" ")
print()

for fruit in ["pomme", "banane", "cerise"]:     # une liste (chapitre 08)
    print(f"J'aime les {fruit}s")


# ---------------------------------------------------------------------------
# 3. range() : GÉNÉRER DES NOMBRES
# ---------------------------------------------------------------------------
# range(fin)               -> 0, 1, ..., fin-1
# range(debut, fin)        -> debut, ..., fin-1
# range(debut, fin, pas)   -> avec un pas
for i in range(5):
    print(i, end=" ")      # 0 1 2 3 4
print()

for i in range(1, 11):
    print(i, end=" ")      # 1 à 10
print()

for i in range(0, 21, 5):
    print(i, end=" ")      # 0 5 10 15 20
print()

for i in range(10, 0, -1):
    print(i, end=" ")      # compte à rebours 10 ... 1
print("🚀 Décollage !")

# Table de multiplication :
n = 7
for i in range(1, 11):
    print(f"{n} x {i:>2} = {n * i:>3}")

# Si on n'a pas besoin de la variable, la convention est d'utiliser _ :
for _ in range(3):
    print("Hip hip hip, hourra !")


# ---------------------------------------------------------------------------
# 4. break, continue, else
# ---------------------------------------------------------------------------
# break    : SORT immédiatement de la boucle
# continue : passe DIRECTEMENT au tour suivant
for i in range(1, 10):
    if i == 6:
        break              # on s'arrête à 6
    if i % 2 == 0:
        continue           # on saute les nombres pairs
    print("Impair :", i)   # 1, 3, 5

# while True + break : le motif classique pour "répéter jusqu'à ce que..."
essais = 0
while True:
    essais += 1
    if essais == 3:        # dans un vrai programme ce serait une saisie utilisateur
        print(f"Bonne réponse après {essais} essais")
        break

# else sur une boucle : s'exécute si la boucle n'a PAS été interrompue par break
nombre = 29
for diviseur in range(2, nombre):
    if nombre % diviseur == 0:
        print(f"{nombre} n'est pas premier (divisible par {diviseur})")
        break
else:
    print(f"{nombre} est premier !")


# ---------------------------------------------------------------------------
# 5. BOUCLES IMBRIQUÉES
# ---------------------------------------------------------------------------
# Une boucle dans une boucle : la boucle intérieure fait TOUS ses tours
# pour CHAQUE tour de la boucle extérieure.
for ligne in range(1, 4):
    for colonne in range(1, 4):
        print(f"({ligne},{colonne})", end=" ")
    print()

# Dessiner un triangle :
for i in range(1, 6):
    print("*" * i)


# ---------------------------------------------------------------------------
# 6. enumerate() ET zip()
# ---------------------------------------------------------------------------
# enumerate donne l'index ET la valeur :
podium = ["Alice", "Bob", "Chloé"]
for position, nom in enumerate(podium, start=1):
    print(f"{position}. {nom}")

# zip parcourt plusieurs séquences EN MÊME TEMPS :
noms = ["Alice", "Bob", "Chloé"]
scores = [92, 85, 78]
for nom, score in zip(noms, scores):
    print(f"{nom:<6} : {score} pts")


# ---------------------------------------------------------------------------
# 7. MOTIFS CLASSIQUES
# ---------------------------------------------------------------------------
# a) ACCUMULATEUR : faire une somme
total = 0
for i in range(1, 101):
    total += i
print("Somme de 1 à 100 =", total)       # 5050  (ou directement sum(range(1, 101)))

# b) COMPTEUR : compter les éléments qui respectent une condition
phrase = "les boucles sont très utiles en programmation"
nb_voyelles = 0
for c in phrase:
    if c in "aeiouyé":
        nb_voyelles += 1
print("Voyelles :", nb_voyelles)

# c) RECHERCHE DU MAXIMUM
temperatures = [12, 18, 25, 9, 21]
maximum = temperatures[0]
for t in temperatures:
    if t > maximum:
        maximum = t
print("Température max :", maximum)       # (ou directement max(temperatures))

# d) CONSTRUIRE UNE CHAÎNE
inverse = ""
for c in "bonjour":
    inverse = c + inverse
print(inverse)                             # ruojnob

print("Fin du chapitre 07 ✅")

# ---------------------------------------------------------------------------
# RÉSUMÉ
# ---------------------------------------------------------------------------
# - while cond:  -> répète tant que c'est vrai (attention aux boucles infinies)
# - for x in sequence:  -> parcourt chaque élément
# - range(debut, fin, pas)  -> fin exclue
# - break sort, continue saute au tour suivant, else si pas de break
# - enumerate(seq) -> (index, valeur)   zip(a, b) -> (a[i], b[i])
