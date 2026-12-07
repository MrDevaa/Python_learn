"""
PROJET 10 (bis) — MINI TRADUCTEUR + COMPTEUR DE MOTS
====================================================
Objectif :
  1. Traduire une phrase mot à mot avec un dictionnaire français -> anglais.
  2. Analyser la fréquence des mots d'un texte.

Notions utilisées : dict, get avec valeur par défaut, Counter, tri par valeur
"""

from collections import Counter

FR_EN = {
    "le": "the", "la": "the", "les": "the", "un": "a", "une": "a",
    "chat": "cat", "chien": "dog", "mange": "eats", "boit": "drinks",
    "souris": "mouse", "lait": "milk", "petit": "small", "grand": "big",
    "et": "and", "je": "I", "tu": "you", "aime": "love", "python": "Python",
}

print("🌍 MINI TRADUCTEUR (français -> anglais)")
phrase = input("Phrase en français : ").strip().lower()

traduction = []
inconnus = set()
for mot in phrase.split():
    if mot in FR_EN:
        traduction.append(FR_EN[mot])
    else:
        traduction.append(f"[{mot}]")     # mot inconnu entre crochets
        inconnus.add(mot)

print("Traduction :", " ".join(traduction))
if inconnus:
    print("Mots inconnus :", ", ".join(sorted(inconnus)))
    # Apprentissage : on peut enrichir le dictionnaire pendant l'exécution
    for mot in sorted(inconnus):
        trad = input(f"  Comment dit-on « {mot} » en anglais ? (Entrée pour passer) ").strip()
        if trad:
            FR_EN[mot] = trad
    print(f"Le dictionnaire contient maintenant {len(FR_EN)} mots.")

# ---------------------------------------------------------------------------
# Partie 2 : fréquence des mots
# ---------------------------------------------------------------------------
texte = """Le petit chat mange la souris. Le grand chien boit le lait.
Le chat et le chien aiment le lait. La souris aime le fromage."""

mots = [m.strip(".,") for m in texte.lower().split()]

# Version "à la main" avec un dict
frequences = {}
for m in mots:
    frequences[m] = frequences.get(m, 0) + 1

print("\n📊 TOP 5 DES MOTS (à la main) :")
for mot, nb in sorted(frequences.items(), key=lambda p: p[1], reverse=True)[:5]:
    print(f"  {mot:<8} {'█' * nb} {nb}")

# Version pro avec Counter
print("\n📊 TOP 5 DES MOTS (avec Counter) :")
for mot, nb in Counter(mots).most_common(5):
    print(f"  {mot:<8} {nb}")

# ---------------------------------------------------------------------------
# 💡 AMÉLIORATIONS POSSIBLES :
#   1. Ajouter la traduction inverse (anglais -> français) en inversant le dict.
#   2. Ignorer les "mots vides" (le, la, et...) dans le top.
#   3. Sauvegarder le dictionnaire enrichi dans un fichier JSON (chapitre 14).
# ---------------------------------------------------------------------------
