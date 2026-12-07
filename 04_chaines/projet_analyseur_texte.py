"""
PROJET 04 — ANALYSEUR DE TEXTE
==============================
Objectif : l'utilisateur tape une phrase, le programme affiche plein de statistiques
et de transformations sur cette phrase.

Notions utilisées : len, méthodes de str, slicing, split/join, f-strings
"""

print("🔎 ANALYSEUR DE TEXTE")
print("=" * 40)
phrase = input("Écris une phrase : ").strip()

mots = phrase.split()
sans_espaces = phrase.replace(" ", "")

print()
print(f"{'Phrase':<22}: {phrase}")
print(f"{'Nombre de caractères':<22}: {len(phrase)}")
print(f"{'Sans les espaces':<22}: {len(sans_espaces)}")
print(f"{'Nombre de mots':<22}: {len(mots)}")
print(f"{'Nombre de « e »':<22}: {phrase.lower().count('e')}")
print(f"{'Première lettre':<22}: {phrase[:1]}")
print(f"{'Dernière lettre':<22}: {phrase[-1:]}")

print()
print("✨ TRANSFORMATIONS")
print("-" * 40)
print(f"MAJUSCULES   : {phrase.upper()}")
print(f"minuscules   : {phrase.lower()}")
print(f"Titre        : {phrase.title()}")
print(f"À l'envers   : {phrase[::-1]}")
print(f"Avec tirets  : {'-'.join(mots)}")
print(f"Initiales    : {''.join(m[0].upper() for m in mots)}")   # on reverra cette syntaxe au chap. 16

# Palindrome : un texte qui se lit pareil dans les deux sens (ex: "Esope reste ici et se repose")
nettoye = sans_espaces.lower()
est_palindrome = nettoye == nettoye[::-1]
print(f"Palindrome ? : {est_palindrome}")

# Code secret façon "verlan" : on inverse chaque mot
secret = " ".join(m[::-1] for m in mots)
print(f"Code secret  : {secret}")

# ---------------------------------------------------------------------------
# 💡 AMÉLIORATIONS POSSIBLES :
#   1. Compter les voyelles (astuce : pour chaque voyelle, phrase.count(voyelle)).
#   2. Trouver le mot le plus long : max(mots, key=len).
#   3. Créer un code de César (décaler chaque lettre) — tu pourras le faire après le chap. 07.
# ---------------------------------------------------------------------------
