"""
La LOGIQUE MÉTIER : toutes les règles de la bibliothèque.

Cette classe ne fait JAMAIS de print() ni d'input() : elle renvoie des valeurs
ou lève des exceptions. C'est l'interface qui décide comment les afficher.
Grâce à ça, on peut la tester automatiquement (voir tests/).
"""

from __future__ import annotations

from collections import Counter
from datetime import date
from typing import Iterator

from .exceptions import (
    LimiteEmpruntsAtteinte,
    LivreIndisponible,
    LivreIntrouvable,
    MembreIntrouvable,
)
from .modeles import Emprunt, Genre, Livre, Membre


class Bibliotheque:
    MAX_EMPRUNTS = 3

    def __init__(self, nom: str, depot):
        self.nom = nom
        self._depot = depot                               # injection de dépendance
        livres, membres, emprunts = depot.charger()
        self._livres: dict[str, Livre] = {l.isbn: l for l in livres}
        self._membres: dict[str, Membre] = {m.identifiant: m for m in membres}
        self._emprunts: list[Emprunt] = emprunts

    # ------------------------------------------------------------------
    # Méthodes spéciales : la bibliothèque se comporte comme une collection de livres
    # ------------------------------------------------------------------
    def __len__(self) -> int:
        return len(self._livres)

    def __contains__(self, isbn: str) -> bool:
        return isbn in self._livres

    def __iter__(self) -> Iterator[Livre]:
        return iter(sorted(self._livres.values(), key=lambda l: l.titre.lower()))

    def __repr__(self) -> str:
        return f"Bibliotheque({self.nom!r}, {len(self)} livres, {len(self._membres)} membres)"

    # ------------------------------------------------------------------
    # Persistance
    # ------------------------------------------------------------------
    def _sauvegarder(self) -> None:
        self._depot.sauvegarder(self._livres.values(), self._membres.values(), self._emprunts)

    # ------------------------------------------------------------------
    # Livres
    # ------------------------------------------------------------------
    def ajouter_livre(self, isbn: str, titre: str, auteur: str, annee: int, genre: Genre = Genre.AUTRE) -> Livre:
        isbn = isbn.replace("-", "").strip()
        if isbn in self._livres:
            raise ValueError(f"Un livre avec l'ISBN {isbn} existe déjà")
        livre = Livre(isbn, titre.strip(), auteur.strip(), annee, genre)
        self._livres[isbn] = livre
        self._sauvegarder()
        return livre

    def livre(self, isbn: str) -> Livre:
        try:
            return self._livres[isbn.replace("-", "").strip()]
        except KeyError:
            raise LivreIntrouvable(isbn) from None

    def rechercher(self, texte: str = "", genre: Genre | None = None) -> list[Livre]:
        """Recherche dans le titre ET l'auteur, sans tenir compte des majuscules."""
        texte = texte.lower()
        return [
            l for l in self
            if (texte in l.titre.lower() or texte in l.auteur.lower())
            and (genre is None or l.genre == genre)
        ]

    def est_disponible(self, isbn: str) -> bool:
        return self._emprunt_en_cours(isbn) is None

    def livres_disponibles(self) -> list[Livre]:
        return [l for l in self if self.est_disponible(l.isbn)]

    # ------------------------------------------------------------------
    # Membres
    # ------------------------------------------------------------------
    def inscrire(self, nom: str, email: str) -> Membre:
        if "@" not in email:
            raise ValueError("Adresse email invalide")
        identifiant = f"M{len(self._membres) + 1:03d}"
        while identifiant in self._membres:                # au cas où des membres auraient été supprimés
            identifiant = f"M{int(identifiant[1:]) + 1:03d}"
        membre = Membre(identifiant, nom.strip().title(), email.strip().lower())
        self._membres[identifiant] = membre
        self._sauvegarder()
        return membre

    def membre(self, identifiant: str) -> Membre:
        try:
            return self._membres[identifiant.strip().upper()]
        except KeyError:
            raise MembreIntrouvable(identifiant) from None

    def membres(self) -> list[Membre]:
        return sorted(self._membres.values(), key=lambda m: m.nom)

    # ------------------------------------------------------------------
    # Emprunts
    # ------------------------------------------------------------------
    def _emprunt_en_cours(self, isbn: str) -> Emprunt | None:
        return next((e for e in self._emprunts if e.isbn == isbn and e.en_cours), None)

    def emprunts_en_cours(self, identifiant_membre: str | None = None) -> list[Emprunt]:
        return [
            e for e in self._emprunts
            if e.en_cours and (identifiant_membre is None or e.identifiant_membre == identifiant_membre)
        ]

    def emprunter(self, isbn: str, identifiant_membre: str, le: date | None = None) -> Emprunt:
        livre = self.livre(isbn)                           # lève LivreIntrouvable si besoin
        membre = self.membre(identifiant_membre)           # lève MembreIntrouvable si besoin
        if not self.est_disponible(livre.isbn):
            raise LivreIndisponible(livre.titre)
        if len(self.emprunts_en_cours(membre.identifiant)) >= self.MAX_EMPRUNTS:
            raise LimiteEmpruntsAtteinte(membre.nom, self.MAX_EMPRUNTS)

        emprunt = Emprunt(livre.isbn, membre.identifiant, le or date.today())
        self._emprunts.append(emprunt)
        livre.nb_emprunts += 1
        self._sauvegarder()
        return emprunt

    def rendre(self, isbn: str, le: date | None = None) -> Emprunt:
        livre = self.livre(isbn)
        emprunt = self._emprunt_en_cours(livre.isbn)
        if emprunt is None:
            raise ValueError(f"« {livre.titre} » n'est pas emprunté")
        emprunt.date_retour = le or date.today()
        self._sauvegarder()
        return emprunt

    def retards(self, aujourd_hui: date | None = None) -> list[tuple[Emprunt, int, float]]:
        """Liste des emprunts en retard : (emprunt, jours de retard, amende), du plus en retard au moins."""
        resultat = [
            (e, e.jours_de_retard(aujourd_hui), e.amende(aujourd_hui))
            for e in self.emprunts_en_cours()
            if e.jours_de_retard(aujourd_hui) > 0
        ]
        return sorted(resultat, key=lambda r: r[1], reverse=True)

    # ------------------------------------------------------------------
    # Statistiques
    # ------------------------------------------------------------------
    def statistiques(self) -> dict:
        en_cours = self.emprunts_en_cours()
        return {
            "livres": len(self),
            "membres": len(self._membres),
            "emprunts_total": len(self._emprunts),
            "emprunts_en_cours": len(en_cours),
            "taux_occupation": len(en_cours) / len(self) if len(self) else 0.0,
            "par_genre": Counter(l.genre.value for l in self),
            "top_livres": sorted(self, key=lambda l: l.nb_emprunts, reverse=True)[:3],
            "lecteurs_actifs": Counter(e.identifiant_membre for e in self._emprunts).most_common(3),
        }
