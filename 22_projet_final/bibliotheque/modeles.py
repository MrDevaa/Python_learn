"""
Modèles de données : ce que manipule l'application.

Chaque modèle sait se convertir en dictionnaire (pour le JSON) et se recréer
depuis un dictionnaire : méthodes vers_dict() et depuis_dict() (@classmethod).
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date, timedelta
from enum import Enum

DUREE_EMPRUNT = timedelta(days=14)
AMENDE_PAR_JOUR = 0.20


class Genre(Enum):
    ROMAN = "roman"
    SCIENCE_FICTION = "science-fiction"
    POLICIER = "policier"
    JEUNESSE = "jeunesse"
    BD = "bd"
    INFORMATIQUE = "informatique"
    HISTOIRE = "histoire"
    AUTRE = "autre"


@dataclass
class Livre:
    isbn: str
    titre: str
    auteur: str
    annee: int
    genre: Genre = Genre.AUTRE
    nb_emprunts: int = 0                 # pour les statistiques

    def __post_init__(self):
        if not self.titre.strip():
            raise ValueError("Le titre est obligatoire")
        if self.annee > date.today().year:
            raise ValueError("L'année ne peut pas être dans le futur")

    def __str__(self):
        return f"{self.titre} — {self.auteur} ({self.annee})"

    def vers_dict(self) -> dict:
        return {
            "isbn": self.isbn,
            "titre": self.titre,
            "auteur": self.auteur,
            "annee": self.annee,
            "genre": self.genre.value,   # un Enum n'est pas convertible en JSON : on garde sa valeur
            "nb_emprunts": self.nb_emprunts,
        }

    @classmethod
    def depuis_dict(cls, d: dict) -> Livre:
        return cls(d["isbn"], d["titre"], d["auteur"], d["annee"], Genre(d["genre"]), d.get("nb_emprunts", 0))


@dataclass
class Membre:
    identifiant: str
    nom: str
    email: str
    inscription: date = field(default_factory=date.today)

    def __str__(self):
        return f"{self.nom} <{self.email}>"

    def vers_dict(self) -> dict:
        return {
            "identifiant": self.identifiant,
            "nom": self.nom,
            "email": self.email,
            "inscription": self.inscription.isoformat(),   # date -> texte "2026-12-07"
        }

    @classmethod
    def depuis_dict(cls, d: dict) -> Membre:
        return cls(d["identifiant"], d["nom"], d["email"], date.fromisoformat(d["inscription"]))


@dataclass
class Emprunt:
    isbn: str
    identifiant_membre: str
    date_emprunt: date
    date_retour: date | None = None

    @property
    def date_limite(self) -> date:
        return self.date_emprunt + DUREE_EMPRUNT

    @property
    def en_cours(self) -> bool:
        return self.date_retour is None

    def jours_de_retard(self, aujourd_hui: date | None = None) -> int:
        reference = self.date_retour or aujourd_hui or date.today()
        return max(0, (reference - self.date_limite).days)

    def amende(self, aujourd_hui: date | None = None) -> float:
        return round(self.jours_de_retard(aujourd_hui) * AMENDE_PAR_JOUR, 2)

    def vers_dict(self) -> dict:
        return {
            "isbn": self.isbn,
            "identifiant_membre": self.identifiant_membre,
            "date_emprunt": self.date_emprunt.isoformat(),
            "date_retour": self.date_retour.isoformat() if self.date_retour else None,
        }

    @classmethod
    def depuis_dict(cls, d: dict) -> Emprunt:
        retour = d.get("date_retour")
        return cls(
            d["isbn"],
            d["identifiant_membre"],
            date.fromisoformat(d["date_emprunt"]),
            date.fromisoformat(retour) if retour else None,
        )
