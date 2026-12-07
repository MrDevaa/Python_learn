"""
Le DÉPÔT (repository) : la seule partie du code qui sait COMMENT les données sont stockées.

Ici on utilise un fichier JSON. Si un jour on passe à une base de données,
seul ce fichier changera.
"""

from __future__ import annotations

import json
from pathlib import Path

from .modeles import Emprunt, Livre, Membre


class DepotJSON:
    def __init__(self, chemin: Path):
        self.chemin = Path(chemin)

    def charger(self) -> tuple[list[Livre], list[Membre], list[Emprunt]]:
        """Charge toutes les données. Renvoie des listes vides si le fichier n'existe pas."""
        if not self.chemin.exists():
            return [], [], []
        try:
            with open(self.chemin, encoding="utf-8") as f:
                donnees = json.load(f)
        except json.JSONDecodeError as e:
            # On ne veut surtout pas écraser un fichier abîmé : on prévient clairement.
            raise RuntimeError(f"Le fichier {self.chemin} est corrompu : {e}") from e

        livres = [Livre.depuis_dict(d) for d in donnees.get("livres", [])]
        membres = [Membre.depuis_dict(d) for d in donnees.get("membres", [])]
        emprunts = [Emprunt.depuis_dict(d) for d in donnees.get("emprunts", [])]
        return livres, membres, emprunts

    def sauvegarder(self, livres, membres, emprunts) -> None:
        self.chemin.parent.mkdir(parents=True, exist_ok=True)
        donnees = {
            "livres": [l.vers_dict() for l in livres],
            "membres": [m.vers_dict() for m in membres],
            "emprunts": [e.vers_dict() for e in emprunts],
        }
        # Écriture "atomique" : on écrit dans un fichier temporaire puis on le renomme.
        # Si le programme plante au milieu, l'ancien fichier reste intact.
        temporaire = self.chemin.with_suffix(".tmp")
        with open(temporaire, "w", encoding="utf-8") as f:
            json.dump(donnees, f, indent=2, ensure_ascii=False)
        temporaire.replace(self.chemin)


class DepotMemoire:
    """Un dépôt qui ne sauvegarde rien : parfait pour les TESTS (même "interface" que DepotJSON)."""

    def charger(self):
        return [], [], []

    def sauvegarder(self, livres, membres, emprunts):
        pass
