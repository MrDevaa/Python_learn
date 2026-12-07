"""
TESTS AUTOMATIQUES avec unittest (inclus dans Python)
=====================================================
Un test vérifie automatiquement qu'une partie du code fait bien ce qu'on attend.
On les relance après chaque modification pour être sûr de n'avoir rien cassé.

Lancer les tests depuis le dossier du projet :
    python -m unittest discover 22_projet_final/tests -v

Chaque méthode qui commence par "test_" est un test.
setUp() est appelée AVANT chaque test : chaque test part d'une bibliothèque neuve.
"""

import sys
import unittest
from datetime import date, timedelta
from pathlib import Path

# Permet d'importer le package "bibliotheque" qui se trouve dans le dossier parent
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from bibliotheque import (  # noqa: E402
    Bibliotheque,
    Genre,
    LimiteEmpruntsAtteinte,
    LivreIndisponible,
    LivreIntrouvable,
    MembreIntrouvable,
)
from bibliotheque.depot import DepotJSON, DepotMemoire  # noqa: E402


class TestBibliotheque(unittest.TestCase):
    def setUp(self):
        self.biblio = Bibliotheque("Test", DepotMemoire())     # aucun fichier écrit pendant les tests
        self.biblio.ajouter_livre("111", "Python pour les nuls", "Jean Dev", 2020, Genre.INFORMATIQUE)
        self.biblio.ajouter_livre("222", "Dune", "Frank Herbert", 1965, Genre.SCIENCE_FICTION)
        self.biblio.ajouter_livre("333", "Fondation", "Isaac Asimov", 1951, Genre.SCIENCE_FICTION)
        self.biblio.ajouter_livre("444", "Hypérion", "Dan Simmons", 1989, Genre.SCIENCE_FICTION)
        self.alice = self.biblio.inscrire("alice martin", "alice@test.fr")

    # --- Livres --------------------------------------------------------
    def test_ajout_et_methodes_speciales(self):
        self.assertEqual(len(self.biblio), 4)
        self.assertIn("222", self.biblio)                         # __contains__
        titres = [l.titre for l in self.biblio]                   # __iter__ (trié par titre)
        self.assertEqual(titres[0], "Dune")

    def test_isbn_en_double_refuse(self):
        with self.assertRaises(ValueError):
            self.biblio.ajouter_livre("111", "Autre", "X", 2000)

    def test_annee_future_refusee(self):
        with self.assertRaises(ValueError):
            self.biblio.ajouter_livre("999", "Futur", "X", date.today().year + 1)

    def test_recherche_insensible_a_la_casse(self):
        resultats = self.biblio.rechercher("HERBERT")
        self.assertEqual([l.isbn for l in resultats], ["222"])

    def test_recherche_par_genre(self):
        self.assertEqual(len(self.biblio.rechercher(genre=Genre.SCIENCE_FICTION)), 3)

    def test_livre_introuvable(self):
        with self.assertRaises(LivreIntrouvable):
            self.biblio.livre("000")

    # --- Membres -------------------------------------------------------
    def test_inscription_normalise_les_donnees(self):
        self.assertEqual(self.alice.nom, "Alice Martin")
        self.assertEqual(self.alice.identifiant, "M001")

    def test_email_invalide(self):
        with self.assertRaises(ValueError):
            self.biblio.inscrire("Bob", "pas-un-email")

    def test_membre_introuvable(self):
        with self.assertRaises(MembreIntrouvable):
            self.biblio.membre("M999")

    # --- Emprunts ------------------------------------------------------
    def test_emprunt_rend_le_livre_indisponible(self):
        self.biblio.emprunter("111", "M001")
        self.assertFalse(self.biblio.est_disponible("111"))
        with self.assertRaises(LivreIndisponible):
            self.biblio.emprunter("111", "M001")

    def test_limite_de_trois_emprunts(self):
        for isbn in ("111", "222", "333"):
            self.biblio.emprunter(isbn, "M001")
        with self.assertRaises(LimiteEmpruntsAtteinte):
            self.biblio.emprunter("444", "M001")

    def test_rendre_libere_le_livre(self):
        self.biblio.emprunter("111", "M001")
        self.biblio.rendre("111")
        self.assertTrue(self.biblio.est_disponible("111"))

    def test_rendre_un_livre_non_emprunte(self):
        with self.assertRaises(ValueError):
            self.biblio.rendre("111")

    def test_amende_en_cas_de_retard(self):
        il_y_a_20_jours = date.today() - timedelta(days=20)
        self.biblio.emprunter("222", "M001", le=il_y_a_20_jours)
        emprunt = self.biblio.rendre("222", le=date.today())
        self.assertEqual(emprunt.jours_de_retard(), 6)            # 20 jours - 14 autorisés
        self.assertAlmostEqual(emprunt.amende(), 1.20)

    def test_liste_des_retards(self):
        self.biblio.emprunter("222", "M001", le=date.today() - timedelta(days=30))
        self.biblio.emprunter("333", "M001", le=date.today())
        retards = self.biblio.retards()
        self.assertEqual(len(retards), 1)
        self.assertEqual(retards[0][0].isbn, "222")

    def test_statistiques(self):
        self.biblio.emprunter("222", "M001")
        stats = self.biblio.statistiques()
        self.assertEqual(stats["emprunts_en_cours"], 1)
        self.assertEqual(stats["top_livres"][0].isbn, "222")
        self.assertEqual(stats["par_genre"]["science-fiction"], 3)


class TestSauvegardeJSON(unittest.TestCase):
    def setUp(self):
        self.chemin = Path(__file__).parent / "_test_temp.json"

    def tearDown(self):                       # appelée APRÈS chaque test : on nettoie
        self.chemin.unlink(missing_ok=True)

    def test_les_donnees_survivent_a_un_redemarrage(self):
        biblio = Bibliotheque("Test", DepotJSON(self.chemin))
        biblio.ajouter_livre("111", "Dune", "Frank Herbert", 1965, Genre.SCIENCE_FICTION)
        membre = biblio.inscrire("Alice", "alice@test.fr")
        biblio.emprunter("111", membre.identifiant)

        rechargee = Bibliotheque("Test", DepotJSON(self.chemin))   # comme si on relançait le programme
        self.assertEqual(len(rechargee), 1)
        self.assertEqual(rechargee.livre("111").genre, Genre.SCIENCE_FICTION)
        self.assertFalse(rechargee.est_disponible("111"))


if __name__ == "__main__":
    unittest.main()
