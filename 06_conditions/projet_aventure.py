"""
PROJET 06 (bis) — JEU D'AVENTURE À CHOIX
========================================
Objectif : un petit "livre dont vous êtes le héros" où chaque choix mène à une fin différente.

Notions utilisées : input, if/elif/else imbriqués, strip/lower
"""

print("🏰 LE DONJON MYSTÉRIEUX")
print("=" * 40)
nom = input("Quel est ton nom, aventurier ? ").strip().title() or "Inconnu"
print(f"\nBienvenue {nom}. Tu te tiens devant l'entrée d'un donjon sombre.")

choix = input("Tu entres (entrer) ou tu fais le tour (tour) ? ").strip().lower()

if choix == "entrer":
    print("\nTu avances dans un couloir. Deux portes : une rouge et une bleue.")
    porte = input("Quelle porte ? (rouge/bleue) ").strip().lower()

    if porte == "rouge":
        print("\nUn dragon dort sur un tas d'or ! 🐉")
        action = input("Tu voles l'or (voler) ou tu repars (partir) ? ").strip().lower()
        if action == "voler":
            print("Le dragon se réveille... 🔥 GAME OVER.")
        elif action == "partir":
            print("Sage décision. Tu sors vivant, mais pauvre. Fin neutre.")
        else:
            print("Tu hésites trop, le dragon te remarque. GAME OVER.")
    elif porte == "bleue":
        print("\nUne fée t'offre un coffre. 🧚")
        coffre = input("Tu l'ouvres ? (oui/non) ").strip().lower()
        if coffre == "oui":
            print(f"💎 Le coffre contient le trésor du royaume ! Bravo {nom}, tu as GAGNÉ !")
        else:
            print("La fée est vexée et te transforme en grenouille. 🐸 GAME OVER.")
    else:
        print("Tu restes planté devant les portes jusqu'à la fin des temps...")

elif choix == "tour":
    print("\nTu trouves une rivière. Un vieux pont branlant la traverse.")
    pont = input("Tu traverses (traverser) ou tu nages (nager) ? ").strip().lower()
    if pont == "nager":
        print("Le courant t'emporte vers un village accueillant. 🏡 Fin heureuse !")
    else:
        print("Le pont s'effondre ! Tu tombes dans l'eau froide. GAME OVER.")
else:
    print("Tu rentres chez toi. L'aventure, ce n'est pas pour tout le monde !")

# ---------------------------------------------------------------------------
# 💡 AMÉLIORATIONS POSSIBLES :
#   1. Ajouter des points de vie qui diminuent selon les choix.
#   2. Ajouter un inventaire (après le chapitre 08 sur les listes).
#   3. Utiliser match/case à la place des if/elif.
# ---------------------------------------------------------------------------
