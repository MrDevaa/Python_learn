"""
PROJET 01 — CARTE DE VISITE EN TEXTE
====================================
Objectif : afficher une jolie carte de visite dans le terminal
en utilisant uniquement print(), sep, end et les caractères spéciaux.

Notions utilisées : print, chaînes, \n, \t, multiplication de texte ("=" * 40)
"""

# Astuce : "=" * 40 répète le caractère "=" 40 fois (on le reverra au chapitre 04)
print("=" * 40)
print("|" + " " * 38 + "|")
print("|        🐍  ALEX DUPONT  🐍            |")
print("|      Développeur Python junior        |")
print("|" + " " * 38 + "|")
print("=" * 40)
print("  📧 Email   :\talex.dupont@exemple.com")
print("  📞 Tél     :\t06 12 34 56 78")
print("  🌍 Ville   :\tParis")
print("  💻 GitHub  :\tgithub.com/alexdupont")
print("=" * 40)
print("Compétences :", "Python", "Git", "SQL", sep=" | ")
print("=" * 40)

# ---------------------------------------------------------------------------
# 💡 À TOI DE JOUER :
#   1. Mets TES informations à la place.
#   2. Ajoute une ligne "Loisirs".
#   3. Dessine un petit logo en art ASCII au-dessus de la carte avec """ ... """.
# ---------------------------------------------------------------------------
