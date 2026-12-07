"""
PROJET 08 — GESTIONNAIRE DE TÂCHES (TO-DO LIST)
===============================================
Objectif : un menu en boucle pour ajouter, afficher, terminer et supprimer des tâches.

Notions utilisées : listes, listes de listes, append/pop, enumerate, while True, match

Chaque tâche est une liste de 2 éléments : [texte, faite?]
    ex : ["Faire les courses", False]
"""

taches = [
    ["Apprendre les listes en Python", True],
    ["Faire le projet to-do", False],
]


def afficher():
    # (les fonctions sont vues au chapitre 11 ; ici elle évite juste de répéter ce code)
    if not taches:
        print("  📭 Aucune tâche. Profite !")
        return
    for numero, (texte, faite) in enumerate(taches, start=1):
        case_cochee = "✅" if faite else "⬜"
        print(f"  {numero}. {case_cochee} {texte}")
    nb_faites = sum(1 for _, faite in taches if faite)
    print(f"  --- {nb_faites}/{len(taches)} terminée(s)")


def demander_numero():
    saisie = input("Numéro de la tâche : ").strip()
    if saisie.isdigit() and 1 <= int(saisie) <= len(taches):
        return int(saisie) - 1          # on convertit le numéro (1..n) en index (0..n-1)
    print("⚠️  Numéro invalide.")
    return None


while True:
    print("\n📝 MA TO-DO LIST")
    afficher()
    print("\n[1] Ajouter  [2] Terminer  [3] Supprimer  [4] Trier  [5] Vider les terminées  [0] Quitter")
    choix = input("Ton choix : ").strip()

    match choix:
        case "1":
            texte = input("Nouvelle tâche : ").strip()
            if texte:
                taches.append([texte, False])
                print(f"➕ « {texte} » ajoutée.")
        case "2":
            i = demander_numero()
            if i is not None:
                taches[i][1] = True          # liste dans une liste : [ligne][colonne]
                print(f"🎉 « {taches[i][0]} » terminée !")
        case "3":
            i = demander_numero()
            if i is not None:
                supprimee = taches.pop(i)
                print(f"🗑️  « {supprimee[0]} » supprimée.")
        case "4":
            # Trie : tâches non faites d'abord, puis ordre alphabétique
            taches.sort(key=lambda t: (t[1], t[0].lower()))
            print("🔃 Tâches triées.")
        case "5":
            taches[:] = [t for t in taches if not t[1]]   # on garde les non terminées
            print("🧹 Tâches terminées retirées.")
        case "0":
            print("👋 À bientôt !")
            break
        case _:
            print("⚠️  Choix inconnu.")

# ---------------------------------------------------------------------------
# 💡 AMÉLIORATIONS POSSIBLES :
#   1. Ajouter une priorité (haute/moyenne/basse) à chaque tâche.
#   2. Permettre de modifier le texte d'une tâche.
#   3. Sauvegarder les tâches dans un fichier JSON (chapitre 14).
#   4. Transformer chaque tâche en dictionnaire (chapitre 10) ou en objet (chapitre 17).
# ---------------------------------------------------------------------------
