"""
PROJET FINAL — POINT D'ENTRÉE
=============================
Lance l'application de gestion de bibliothèque :

    python 22_projet_final/main.py

Au premier lancement, des données de démonstration sont créées.
Elles sont ensuite sauvegardées dans 22_projet_final/donnees/bibliotheque.json.
"""

from datetime import date, timedelta
from pathlib import Path

from bibliotheque import Bibliotheque, Genre
from bibliotheque.depot import DepotJSON
from bibliotheque.interface import InterfaceConsole

FICHIER_DONNEES = Path(__file__).parent / "donnees" / "bibliotheque.json"


def remplir_demo(biblio: Bibliotheque) -> None:
    """Ajoute quelques livres, membres et emprunts pour tester l'application."""
    livres = [
        ("9782070612758", "Le Petit Prince", "Antoine de Saint-Exupéry", 1943, Genre.JEUNESSE),
        ("9782070368228", "1984", "George Orwell", 1949, Genre.SCIENCE_FICTION),
        ("9782266320481", "Dune", "Frank Herbert", 1965, Genre.SCIENCE_FICTION),
        ("9782253004226", "Le Crime de l'Orient-Express", "Agatha Christie", 1934, Genre.POLICIER),
        ("9782070408504", "L'Étranger", "Albert Camus", 1942, Genre.ROMAN),
        ("9782412046739", "Apprendre à programmer avec Python", "Gérard Swinnen", 2012, Genre.INFORMATIQUE),
        ("9782203001169", "Tintin au Tibet", "Hergé", 1960, Genre.BD),
        ("9782070360024", "Les Misérables", "Victor Hugo", 1862, Genre.ROMAN),
    ]
    for isbn, titre, auteur, annee, genre in livres:
        biblio.ajouter_livre(isbn, titre, auteur, annee, genre)

    alice = biblio.inscrire("Alice Martin", "alice@exemple.fr")
    bob = biblio.inscrire("Bob Durand", "bob@exemple.fr")
    biblio.inscrire("Chloé Petit", "chloe@exemple.fr")

    aujourd_hui = date.today()
    # Un emprunt rendu, un en cours, un EN RETARD (pour voir les amendes)
    biblio.emprunter("9782070368228", alice.identifiant, le=aujourd_hui - timedelta(days=30))
    biblio.rendre("9782070368228", le=aujourd_hui - timedelta(days=20))
    biblio.emprunter("9782266320481", alice.identifiant, le=aujourd_hui - timedelta(days=3))
    biblio.emprunter("9782253004226", bob.identifiant, le=aujourd_hui - timedelta(days=25))


def main() -> None:
    premier_lancement = not FICHIER_DONNEES.exists()
    biblio = Bibliotheque("Bibliothèque Python", DepotJSON(FICHIER_DONNEES))
    if premier_lancement:
        remplir_demo(biblio)
        print("✨ Données de démonstration créées.")
    InterfaceConsole(biblio).lancer()


if __name__ == "__main__":
    main()
