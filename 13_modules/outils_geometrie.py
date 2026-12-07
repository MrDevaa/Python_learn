"""
outils_geometrie.py — UN MODULE CRÉÉ PAR NOUS
=============================================
Ce fichier n'est pas fait pour être lancé directement : il est IMPORTÉ par cours.py.
Tout fichier .py peut devenir un module qu'on importe depuis un autre fichier.
"""

import math

PI = math.pi


def aire_cercle(rayon: float) -> float:
    """Renvoie l'aire d'un cercle."""
    return PI * rayon ** 2


def aire_rectangle(longueur: float, largeur: float) -> float:
    """Renvoie l'aire d'un rectangle."""
    return longueur * largeur


def distance(a: tuple[float, float], b: tuple[float, float]) -> float:
    """Distance entre deux points (x, y)."""
    return math.dist(a, b)


def _fonction_interne():
    """Le _ au début signale : "usage interne, ne pas utiliser depuis l'extérieur"."""
    return "secret"


# Ce bloc ne s'exécute QUE si on lance ce fichier directement (python outils_geometrie.py),
# PAS quand on l'importe. Idéal pour tester son module.
if __name__ == "__main__":
    print("Test du module :")
    print(aire_cercle(1))
    print(distance((0, 0), (3, 4)))
