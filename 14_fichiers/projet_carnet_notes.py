"""
PROJET 14 — CARNET DE NOTES SAUVEGARDÉ (JSON + export CSV)
==========================================================
Objectif : gérer les notes d'élèves. Les données sont SAUVEGARDÉES dans un fichier JSON :
quand on relance le programme, on retrouve tout !

Notions utilisées : json.load/dump, csv.writer, pathlib, fonctions, dict de listes

Structure du JSON :
    { "Alice": [15, 12.5, 18], "Bob": [9, 14] }
"""

import csv
import json
from pathlib import Path

DOSSIER = Path(__file__).parent / "donnees"
FICHIER_JSON = DOSSIER / "carnet_notes.json"
FICHIER_CSV = DOSSIER / "bulletin.csv"


def charger():
    """Charge le carnet depuis le JSON, ou renvoie un carnet vide la première fois."""
    if not FICHIER_JSON.exists():
        return {}
    with open(FICHIER_JSON, encoding="utf-8") as f:
        return json.load(f)


def sauvegarder(carnet):
    DOSSIER.mkdir(exist_ok=True)
    with open(FICHIER_JSON, "w", encoding="utf-8") as f:
        json.dump(carnet, f, indent=2, ensure_ascii=False)


def moyenne(notes):
    return sum(notes) / len(notes) if notes else None


def afficher(carnet):
    if not carnet:
        print("  (carnet vide)")
        return
    print(f"  {'Élève':<12}{'Notes':<28}{'Moyenne':>8}")
    print("  " + "-" * 48)
    for eleve, notes in sorted(carnet.items()):
        m = moyenne(notes)
        texte_notes = ", ".join(f"{n:g}" for n in notes) or "—"
        texte_moy = f"{m:.2f}" if m is not None else "—"
        print(f"  {eleve:<12}{texte_notes:<28}{texte_moy:>8}")
    toutes = [n for notes in carnet.values() for n in notes]
    if toutes:
        print(f"\n  Moyenne de la classe : {moyenne(toutes):.2f}")


def saisir_note():
    texte = input("Note (0-20) : ").strip().replace(",", ".")
    # Vérification sans exception : au plus un point, le reste en chiffres
    if texte.replace(".", "", 1).isdigit() and 0 <= float(texte) <= 20:
        return float(texte)
    print("  ⚠️  Note invalide.")
    return None


def exporter_csv(carnet):
    DOSSIER.mkdir(exist_ok=True)
    with open(FICHIER_CSV, "w", newline="", encoding="utf-8-sig") as f:   # -sig : pour qu'Excel lise bien les accents
        writer = csv.writer(f, delimiter=";")                              # ; = séparateur d'Excel en français
        writer.writerow(["Élève", "Nombre de notes", "Moyenne", "Mention"])
        for eleve, notes in sorted(carnet.items()):
            m = moyenne(notes)
            if m is None:
                mention = "—"
            elif m >= 16:
                mention = "Très bien"
            elif m >= 14:
                mention = "Bien"
            elif m >= 10:
                mention = "Admis"
            else:
                mention = "Insuffisant"
            writer.writerow([eleve, len(notes), f"{m:.2f}".replace(".", ",") if m is not None else "", mention])
    print(f"  📤 Exporté vers {FICHIER_CSV}")


def main():
    carnet = charger()
    print(f"📚 CARNET DE NOTES — {len(carnet)} élève(s) chargé(s) depuis {FICHIER_JSON.name}")

    while True:
        print("\n[1] Afficher  [2] Ajouter un élève  [3] Ajouter une note  [4] Supprimer un élève  [5] Exporter CSV  [0] Quitter")
        choix = input("Choix : ").strip()

        if choix == "1":
            afficher(carnet)
        elif choix == "2":
            nom = input("Nom de l'élève : ").strip().title()
            if nom and nom not in carnet:
                carnet[nom] = []
                sauvegarder(carnet)
                print(f"  ✅ {nom} ajouté.")
            else:
                print("  ⚠️  Nom vide ou déjà existant.")
        elif choix == "3":
            nom = input("Nom de l'élève : ").strip().title()
            if nom not in carnet:
                print("  ⚠️  Élève inconnu.")
                continue
            note = saisir_note()
            if note is not None:
                carnet[nom].append(note)
                sauvegarder(carnet)            # on sauvegarde après CHAQUE modification
                print(f"  ✅ Note ajoutée. Nouvelle moyenne : {moyenne(carnet[nom]):.2f}")
        elif choix == "4":
            nom = input("Nom de l'élève : ").strip().title()
            if carnet.pop(nom, None) is not None:
                sauvegarder(carnet)
                print(f"  🗑️  {nom} supprimé.")
            else:
                print("  ⚠️  Élève inconnu.")
        elif choix == "5":
            exporter_csv(carnet)
        elif choix == "0":
            print("💾 Données sauvegardées. À bientôt !")
            break


if __name__ == "__main__":
    main()

# ---------------------------------------------------------------------------
# 💡 AMÉLIORATIONS POSSIBLES :
#   1. Ajouter des matières : { "Alice": { "maths": [..], "français": [..] } }.
#   2. Importer des notes depuis un fichier CSV.
#   3. Gérer un fichier JSON corrompu avec try/except (chapitre 15).
# ---------------------------------------------------------------------------
