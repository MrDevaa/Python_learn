"""
CHAPITRE 05 — ENTRÉES ET SORTIES (input / print)
================================================

Ce que tu vas apprendre :
  1. Demander une information à l'utilisateur avec input()
  2. Convertir la saisie (input renvoie TOUJOURS une str)
  3. Nettoyer la saisie (strip, lower)
  4. Bien présenter les résultats

⚠️ Ce fichier pose des questions : réponds dans le terminal !
"""

# ---------------------------------------------------------------------------
# 1. input() : LIRE CE QUE TAPE L'UTILISATEUR
# ---------------------------------------------------------------------------
# input("message") affiche le message, attend que l'utilisateur tape quelque chose
# et appuie sur Entrée, puis RENVOIE le texte tapé.

prenom = input("Comment tu t'appelles ? ")
print(f"Enchanté {prenom} !")


# ---------------------------------------------------------------------------
# 2. input() RENVOIE TOUJOURS UNE CHAÎNE (str)
# ---------------------------------------------------------------------------
age_texte = input("Quel âge as-tu ? ")
print("Type reçu :", type(age_texte))        # <class 'str'> même si on tape 25 !

# ❌ age_texte + 1  -> TypeError: can only concatenate str (not "int") to str
# ✅ On convertit :
age = int(age_texte)
print(f"L'année prochaine tu auras {age + 1} ans.")

# En une seule ligne (forme la plus courante) :
taille = float(input("Ta taille en mètres (ex: 1.75) ? "))
print(f"Tu mesures {taille * 100:.0f} cm.")

# ⚠️ Si l'utilisateur tape "abc" à la place d'un nombre -> ValueError.
# On apprendra à gérer ça proprement avec try/except au chapitre 15.
# En attendant, on peut vérifier avec .isdigit() (vu au chapitre 04) :
saisie = input("Un nombre entier positif : ")
if saisie.isdigit():                        # if = condition (chapitre 06)
    print(f"Le double de {saisie} est {int(saisie) * 2}")
else:
    print(f"« {saisie} » n'est pas un entier positif.")


# ---------------------------------------------------------------------------
# 3. NETTOYER LA SAISIE
# ---------------------------------------------------------------------------
# Les utilisateurs tapent souvent des espaces en trop ou des majuscules au hasard.
# On "normalise" donc la réponse avec .strip() et .lower() :
reponse = input("Aimes-tu Python ? (oui/non) ").strip().lower()
#   "  OUI " -> "oui"
print(f"Réponse normalisée : '{reponse}'")

# Lire plusieurs valeurs sur une seule ligne :
ligne = input("Tape deux nombres séparés par un espace : ")
morceaux = ligne.split()                    # ["3", "4"]
if len(morceaux) == 2 and morceaux[0].isdigit() and morceaux[1].isdigit():
    a, b = int(morceaux[0]), int(morceaux[1])
    print(f"{a} + {b} = {a + b}")
else:
    print("Il fallait exactement deux nombres entiers.")


# ---------------------------------------------------------------------------
# 4. BIEN PRÉSENTER LES RÉSULTATS
# ---------------------------------------------------------------------------
print()
print("╔" + "═" * 30 + "╗")
print(f"║{'RÉCAPITULATIF':^30}║")
print("╠" + "═" * 30 + "╣")
print(f"║ {'Prénom':<10}: {prenom:<17}║")
print(f"║ {'Âge':<10}: {age:<17}║")
print(f"║ {'Taille':<10}: {taille:<17.2f}║")
print("╚" + "═" * 30 + "╝")

# print() peut aussi écrire dans un fichier ou sur la sortie d'erreur :
import sys
print("Ceci est un message d'erreur (stderr)", file=sys.stderr)

print("Fin du chapitre 05 ✅")

# ---------------------------------------------------------------------------
# RÉSUMÉ
# ---------------------------------------------------------------------------
# - input("question") renvoie TOUJOURS une str
# - int(input(...)) / float(input(...)) pour obtenir un nombre
# - .strip().lower() pour nettoyer une réponse
# - .split() pour lire plusieurs valeurs sur une ligne
