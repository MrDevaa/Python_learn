"""
Exceptions de l'application.

Toutes héritent de BibliothequeErreur : l'interface peut donc attraper TOUTES les
erreurs "métier" avec un seul `except BibliothequeErreur`, tout en laissant passer
les vrais bugs (TypeError, etc.).
"""


class BibliothequeErreur(Exception):
    """Erreur de base de l'application."""


class LivreIntrouvable(BibliothequeErreur):
    def __init__(self, isbn: str):
        super().__init__(f"Aucun livre avec l'ISBN {isbn}")
        self.isbn = isbn


class MembreIntrouvable(BibliothequeErreur):
    def __init__(self, identifiant: str):
        super().__init__(f"Aucun membre avec l'identifiant {identifiant}")
        self.identifiant = identifiant


class LivreIndisponible(BibliothequeErreur):
    def __init__(self, titre: str):
        super().__init__(f"« {titre} » est déjà emprunté")


class LimiteEmpruntsAtteinte(BibliothequeErreur):
    def __init__(self, nom: str, limite: int):
        super().__init__(f"{nom} a déjà {limite} emprunts en cours (maximum autorisé)")
