"""
PROJET 10 — CARNET DE CONTACTS
==============================
Objectif : un carnet d'adresses en mémoire avec recherche, ajout, modification, suppression.

Notions utilisées : dict de dicts, get, in, items, del, compréhensions, match

Structure des données :
    contacts = {
        "alice martin": {"nom": "Alice Martin", "tel": "06...", "email": "...", "ville": "..."},
        ...
    }
La clé est le nom en minuscules -> la recherche ne dépend pas des majuscules.
"""

contacts = {
    "alice martin": {"nom": "Alice Martin", "tel": "06 11 22 33 44", "email": "alice@mail.fr", "ville": "Paris"},
    "bob durand": {"nom": "Bob Durand", "tel": "07 55 66 77 88", "email": "bob@mail.fr", "ville": "Lyon"},
    "chloé petit": {"nom": "Chloé Petit", "tel": "06 99 88 77 66", "email": "", "ville": "Paris"},
}

CHAMPS = ("tel", "email", "ville")


def afficher_contact(fiche):
    print(f"  👤 {fiche['nom']}")
    for champ in CHAMPS:
        print(f"     {champ:<6}: {fiche.get(champ) or '—'}")


while True:
    print(f"\n📒 CARNET DE CONTACTS ({len(contacts)} contacts)")
    print("[1] Lister  [2] Chercher  [3] Ajouter  [4] Modifier  [5] Supprimer  [6] Stats par ville  [0] Quitter")
    choix = input("Choix : ").strip()

    match choix:
        case "1":
            for cle in sorted(contacts):
                afficher_contact(contacts[cle])

        case "2":
            recherche = input("Nom (ou partie du nom) : ").strip().lower()
            # compréhension de dict pour filtrer
            trouves = {cle: fiche for cle, fiche in contacts.items() if recherche in cle}
            if trouves:
                for fiche in trouves.values():
                    afficher_contact(fiche)
            else:
                print("  🔍 Aucun résultat.")

        case "3":
            nom = input("Nom complet : ").strip().title()
            cle = nom.lower()
            if not nom:
                print("  ⚠️  Nom obligatoire.")
            elif cle in contacts:
                print("  ⚠️  Ce contact existe déjà.")
            else:
                fiche = {"nom": nom}
                for champ in CHAMPS:
                    fiche[champ] = input(f"{champ} : ").strip()
                contacts[cle] = fiche
                print(f"  ✅ {nom} ajouté.")

        case "4":
            cle = input("Nom du contact à modifier : ").strip().lower()
            fiche = contacts.get(cle)
            if fiche is None:
                print("  ⚠️  Contact introuvable.")
            else:
                print("  (laisse vide pour garder la valeur actuelle)")
                for champ in CHAMPS:
                    nouveau = input(f"{champ} [{fiche.get(champ, '')}] : ").strip()
                    if nouveau:
                        fiche[champ] = nouveau
                print("  ✏️  Contact mis à jour.")

        case "5":
            cle = input("Nom du contact à supprimer : ").strip().lower()
            if cle in contacts:
                supprime = contacts.pop(cle)
                print(f"  🗑️  {supprime['nom']} supprimé.")
            else:
                print("  ⚠️  Contact introuvable.")

        case "6":
            par_ville = {}
            for fiche in contacts.values():
                ville = fiche.get("ville") or "Inconnue"
                par_ville.setdefault(ville, []).append(fiche["nom"])
            for ville, noms in sorted(par_ville.items()):
                print(f"  🏙️  {ville} ({len(noms)}) : {', '.join(noms)}")

        case "0":
            print("👋 Au revoir !")
            break

        case _:
            print("  ⚠️  Choix inconnu.")

# ---------------------------------------------------------------------------
# 💡 AMÉLIORATIONS POSSIBLES :
#   1. Vérifier qu'un email contient bien un "@".
#   2. Ajouter une date d'anniversaire et lister les anniversaires du mois.
#   3. Sauvegarder le carnet dans un fichier JSON (chapitre 14) — un dict se convertit directement !
# ---------------------------------------------------------------------------
