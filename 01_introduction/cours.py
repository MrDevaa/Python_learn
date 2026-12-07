"""
CHAPITRE 01 — INTRODUCTION À PYTHON
===================================

Ce que tu vas apprendre :
  1. Ce qu'est Python et comment lancer un programme
  2. Afficher du texte avec print()
  3. Écrire des commentaires
  4. Les règles de syntaxe de base (indentation, majuscules, etc.)

Lance ce fichier avec :   python 01_introduction/cours.py
"""

# ---------------------------------------------------------------------------
# 1. QU'EST-CE QUE PYTHON ?
# ---------------------------------------------------------------------------
# Python est un langage de programmation :
#   - simple à lire (il ressemble presque à de l'anglais),
#   - "interprété" : pas besoin de compiler, on lance directement le fichier,
#   - très utilisé : web, data science, IA, automatisation, jeux, scripts...
#
# Un programme Python = un fichier texte qui finit par ".py".
# Python lit le fichier de HAUT en BAS, ligne par ligne, et exécute chaque instruction.
#
# Deux façons d'utiliser Python :
#   a) Lancer un fichier :           python mon_fichier.py
#   b) Le mode interactif (REPL) :   tape juste "python" dans le terminal,
#      puis écris du code ligne par ligne. Tape exit() pour quitter.


# ---------------------------------------------------------------------------
# 2. AFFICHER DU TEXTE : print()
# ---------------------------------------------------------------------------
# print() est une FONCTION : elle affiche ce qu'on lui donne entre parenthèses.
# Le texte doit être entre guillemets "..." ou apostrophes '...'.

print("Bonjour le monde !")
print('Ça marche aussi avec des apostrophes')

# On peut afficher des nombres (sans guillemets) :
print(42)
print(3.14)

# On peut afficher plusieurs choses d'un coup, séparées par des virgules.
# print ajoute automatiquement un espace entre chaque élément :
print("J'ai", 25, "ans")

# Le paramètre sep change le séparateur (par défaut un espace) :
print("2026", "12", "07", sep="-")        # 2026-12-07

# Le paramètre end change ce qui est mis à la fin (par défaut un retour à la ligne) :
print("Chargement", end="")
print("...", end=" ")
print("terminé !")

# print() tout seul affiche une ligne vide :
print()

# Caractères spéciaux (séquences d'échappement) :
#   \n  -> retour à la ligne
#   \t  -> tabulation
#   \\  -> un vrai antislash
#   \"  -> un guillemet dans une chaîne entre guillemets
print("Ligne 1\nLigne 2")
print("Nom:\tAlice")
print("Elle a dit : \"Salut !\"")

# Texte sur plusieurs lignes avec les triples guillemets :
print("""
  *  Python  *
 ***  c'est  ***
*****  cool  *****
""")


# ---------------------------------------------------------------------------
# 3. LES COMMENTAIRES
# ---------------------------------------------------------------------------
# Un commentaire commence par # : Python l'IGNORE complètement.
# Il sert à expliquer le code aux humains (toi dans 6 mois, ou tes collègues).

print("Ceci s'affiche")   # un commentaire en fin de ligne
# print("Ceci ne s'affiche PAS car la ligne est commentée")

# Les triples guillemets au début d'un fichier / d'une fonction s'appellent
# une "docstring" : c'est la documentation officielle (voir le haut du fichier).


# ---------------------------------------------------------------------------
# 4. RÈGLES DE SYNTAXE IMPORTANTES
# ---------------------------------------------------------------------------
# a) Python est SENSIBLE À LA CASSE : print ≠ Print ≠ PRINT
#    Print("x")  -> erreur : NameError: name 'Print' is not defined
#
# b) L'INDENTATION (les espaces en début de ligne) a un SENS en Python.
#    On ne met pas d'espaces au hasard ! On indente (4 espaces) uniquement
#    à l'intérieur d'un bloc (if, for, def, class...). On verra ça plus tard.
#
# c) Une instruction par ligne (pas besoin de ; à la fin comme en C/Java).
#
# d) Quand ton code a une erreur, Python affiche un "Traceback".
#    Lis la DERNIÈRE ligne : elle dit le type d'erreur et pourquoi.
#    Exemple :
#        File "cours.py", line 3
#            print("Bonjour"
#        SyntaxError: '(' was never closed
#    -> Il manque une parenthèse fermante à la ligne 3.


# ---------------------------------------------------------------------------
# 5. LE ZEN DE PYTHON
# ---------------------------------------------------------------------------
# La philosophie du langage. Décommente la ligne suivante pour la lire :
# import this

print("Fin du chapitre 01 ✅")

# ---------------------------------------------------------------------------
# RÉSUMÉ
# ---------------------------------------------------------------------------
# - print(...) affiche, sep= et end= changent le séparateur et la fin
# - # pour un commentaire, """...""" pour une docstring / texte multi-lignes
# - \n = nouvelle ligne, \t = tabulation
# - Python est sensible à la casse et à l'indentation
