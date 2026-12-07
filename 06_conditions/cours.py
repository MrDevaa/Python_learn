"""
CHAPITRE 06 — LES CONDITIONS
============================

Ce que tu vas apprendre :
  1. if / elif / else
  2. L'indentation des blocs
  3. Les conditions combinées et imbriquées
  4. La "vérité" des valeurs (truthy / falsy)
  5. L'expression conditionnelle (opérateur ternaire)
  6. match / case (Python 3.10+)
"""

# ---------------------------------------------------------------------------
# 1. if : EXÉCUTER DU CODE SEULEMENT SI UNE CONDITION EST VRAIE
# ---------------------------------------------------------------------------
# Syntaxe :
#   if condition:
#       instructions (indentées de 4 espaces)
#
# ⚠️ Les deux-points : à la fin de la ligne du if sont OBLIGATOIRES.
# ⚠️ Tout ce qui est indenté sous le if fait partie du bloc.

age = 20
if age >= 18:
    print("Tu es majeur.")
    print("Tu peux voter.")        # aussi dans le bloc du if
print("Cette ligne s'affiche toujours (elle n'est pas indentée).")


# ---------------------------------------------------------------------------
# 2. if / else : SINON...
# ---------------------------------------------------------------------------
temperature = 12
if temperature > 20:
    print("Il fait chaud, short !")
else:
    print("Il fait frais, pull !")


# ---------------------------------------------------------------------------
# 3. if / elif / else : PLUSIEURS CAS
# ---------------------------------------------------------------------------
# elif = "else if". Python teste les conditions DANS L'ORDRE et s'arrête
# à la PREMIÈRE qui est vraie. Le else (facultatif) attrape tout le reste.
note = 14
if note >= 16:
    mention = "Très bien"
elif note >= 14:
    mention = "Bien"
elif note >= 12:
    mention = "Assez bien"
elif note >= 10:
    mention = "Passable"
else:
    mention = "Recalé"
print(f"Note {note} -> {mention}")

# ⚠️ L'ordre compte ! Si on avait mis "note >= 10" en premier,
#    un 18 aurait obtenu "Passable".


# ---------------------------------------------------------------------------
# 4. CONDITIONS COMBINÉES ET IMBRIQUÉES
# ---------------------------------------------------------------------------
age = 16
avec_parent = True

# Combinées avec and / or / not
if age >= 18 or avec_parent:
    print("Entrée autorisée au concert.")

# Intervalle (comparaison enchaînée)
heure = 14
if 12 <= heure < 14:
    print("C'est l'heure du déjeuner.")
elif 9 <= heure < 18:
    print("C'est l'heure de travailler.")

# Imbriquées (un if dans un if) — à éviter quand c'est trop profond
a_un_compte = True
mot_de_passe_ok = False
if a_un_compte:
    if mot_de_passe_ok:
        print("Connexion réussie")
    else:
        print("Mot de passe incorrect")
else:
    print("Crée d'abord un compte")

# Tester l'appartenance avec in
fruit = "kiwi"
if fruit in ("pomme", "kiwi", "banane"):
    print(f"Nous avons des {fruit}s en stock.")


# ---------------------------------------------------------------------------
# 5. TRUTHY / FALSY : LA "VÉRITÉ" DES VALEURS
# ---------------------------------------------------------------------------
# Dans un if, n'importe quelle valeur est convertie en bool :
#   FALSY (faux) : False, 0, 0.0, "" (chaîne vide), [], {}, (), None
#   TRUTHY (vrai) : tout le reste
pseudo = ""
if pseudo:                       # équivaut à : if pseudo != ""
    print(f"Salut {pseudo}")
else:
    print("Tu n'as pas de pseudo.")

panier = []
if not panier:                   # équivaut à : if len(panier) == 0
    print("Ton panier est vide.")


# ---------------------------------------------------------------------------
# 6. EXPRESSION CONDITIONNELLE (ternaire) : tout sur une ligne
# ---------------------------------------------------------------------------
# valeur_si_vrai if condition else valeur_si_faux
age = 15
statut = "majeur" if age >= 18 else "mineur"
print(f"Statut : {statut}")

nb = 7
print(f"{nb} est {'pair' if nb % 2 == 0 else 'impair'}")


# ---------------------------------------------------------------------------
# 7. match / case (Python 3.10+) : LE "SWITCH" DE PYTHON
# ---------------------------------------------------------------------------
# Pratique pour comparer une valeur à plusieurs possibilités.
commande = "aide"
match commande:
    case "start" | "go":                    # | = "ou"
        print("Démarrage...")
    case "stop":
        print("Arrêt.")
    case "aide":
        print("Commandes : start, stop, aide")
    case _:                                 # _ = tous les autres cas (comme else)
        print("Commande inconnue")

# match sait aussi "déstructurer" des données (pattern matching) :
point = (0, 5)
match point:
    case (0, 0):
        print("Origine")
    case (0, y):
        print(f"Sur l'axe vertical, y = {y}")
    case (x, 0):
        print(f"Sur l'axe horizontal, x = {x}")
    case (x, y) if x == y:                  # avec une condition (garde)
        print("Sur la diagonale")
    case (x, y):
        print(f"Point quelconque ({x}, {y})")

# Petit bonus : l'opérateur "morse" := (Python 3.8+) affecte ET teste en même temps
mot = "anticonstitutionnellement"
if (longueur := len(mot)) > 10:
    print(f"Mot très long : {longueur} lettres")

print("Fin du chapitre 06 ✅")

# ---------------------------------------------------------------------------
# RÉSUMÉ
# ---------------------------------------------------------------------------
# - if cond:  /  elif cond:  /  else:    -> n'oublie pas les : et l'indentation
# - Python s'arrête à la PREMIÈRE condition vraie
# - valeurs falsy : 0, "", [], {}, None, False
# - x if cond else y  pour une condition sur une ligne
# - match valeur: case ...: case _:  pour plusieurs cas
