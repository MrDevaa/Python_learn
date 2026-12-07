"""
PROJET 09 (bis) — COMPARATEUR DE TEXTES
=======================================
Objectif : comparer le vocabulaire de deux textes grâce aux ensembles.

Notions utilisées : set, |, &, -, ^, compréhension de set, tuple
"""

texte1 = """Python est un langage de programmation simple et puissant.
Python est utilisé pour le web, la data et l'intelligence artificielle."""

texte2 = """Java est un langage de programmation robuste.
Java est utilisé pour le web, les applications mobiles et les entreprises."""

PONCTUATION = ".,;:!?'\"()"
MOTS_VIDES = {"est", "un", "de", "et", "le", "la", "les", "pour", "l"}


def mots_de(texte):
    """Renvoie l'ensemble des mots significatifs d'un texte (en minuscules)."""
    for signe in PONCTUATION:
        texte = texte.replace(signe, " ")
    return {mot for mot in texte.lower().split() if mot not in MOTS_VIDES}


mots1 = mots_de(texte1)
mots2 = mots_de(texte2)

communs = mots1 & mots2
seulement_1 = mots1 - mots2
seulement_2 = mots2 - mots1
tous = mots1 | mots2

# Indice de Jaccard : proportion de mots partagés (0 = rien en commun, 1 = identique)
similarite = len(communs) / len(tous)

print("📊 COMPARAISON DE VOCABULAIRE")
print("=" * 50)
print(f"Mots du texte 1   ({len(mots1):>2}) : {sorted(mots1)}")
print(f"Mots du texte 2   ({len(mots2):>2}) : {sorted(mots2)}")
print(f"En commun         ({len(communs):>2}) : {sorted(communs)}")
print(f"Seulement texte 1 ({len(seulement_1):>2}) : {sorted(seulement_1)}")
print(f"Seulement texte 2 ({len(seulement_2):>2}) : {sorted(seulement_2)}")
print(f"Similarité        : {similarite:.0%}")

# Les lettres utilisées dans un texte mais pas dans l'autre
lettres1 = {c for c in texte1.lower() if c.isalpha()}
lettres2 = {c for c in texte2.lower() if c.isalpha()}
print(f"\nLettres présentes dans un seul des deux textes : {sorted(lettres1 ^ lettres2)}")

# Pangramme : un texte qui contient toutes les lettres de l'alphabet
alphabet = set("abcdefghijklmnopqrstuvwxyz")
phrase = "Portez ce vieux whisky au juge blond qui fume"
manquantes = alphabet - set(phrase.lower())
print(f"\n« {phrase} » est un pangramme ? {not manquantes}")

# ---------------------------------------------------------------------------
# 💡 AMÉLIORATIONS POSSIBLES :
#   1. Demander les deux textes à l'utilisateur avec input().
#   2. Lire les textes depuis deux fichiers .txt (chapitre 14).
#   3. Trouver les mots les plus fréquents (chapitre 10 : dictionnaires).
# ---------------------------------------------------------------------------
