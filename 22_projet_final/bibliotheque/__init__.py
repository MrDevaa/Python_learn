"""
Package `bibliotheque` : une application de gestion de bibliothèque.

Le fichier __init__.py est exécuté quand on fait `import bibliotheque`.
On y "ré-exporte" les éléments principaux pour simplifier les imports :
    from bibliotheque import Bibliotheque, Livre
au lieu de :
    from bibliotheque.services import Bibliotheque
    from bibliotheque.modeles import Livre
"""

from .exceptions import (
    BibliothequeErreur,
    LimiteEmpruntsAtteinte,
    LivreIndisponible,
    LivreIntrouvable,
    MembreIntrouvable,
)
from .modeles import Emprunt, Genre, Livre, Membre
from .services import Bibliotheque

__all__ = [
    "Bibliotheque",
    "Livre",
    "Membre",
    "Emprunt",
    "Genre",
    "BibliothequeErreur",
    "LivreIntrouvable",
    "MembreIntrouvable",
    "LivreIndisponible",
    "LimiteEmpruntsAtteinte",
]

__version__ = "1.0.0"
