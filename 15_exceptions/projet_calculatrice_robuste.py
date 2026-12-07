"""
PROJET 15 — CALCULATRICE ROBUSTE (qui ne plante jamais)
=======================================================
Objectif : une calculatrice en ligne de commande. L'utilisateur tape une opération
comme "12.5 * 4" ou "sqrt 16". Toutes les erreurs sont gérées proprement.
L'historique est sauvegardé dans un fichier, en gérant aussi les erreurs de fichier.

Notions utilisées : try/except/else/finally, raise, exceptions personnalisées,
                    dict de fonctions, fichiers
"""

import math
import operator
from pathlib import Path

HISTORIQUE = Path(__file__).parent / "donnees" / "historique_calculs.txt"


class ErreurCalcul(Exception):
    """Erreur de base de la calculatrice."""


class OperateurInconnu(ErreurCalcul):
    pass


class FormatInvalide(ErreurCalcul):
    pass


# Dictionnaire symbole -> fonction (le module operator fournit + - * / sous forme de fonctions)
OPERATIONS_BINAIRES = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul,
    "x": operator.mul,
    "/": operator.truediv,
    "//": operator.floordiv,
    "%": operator.mod,
    "^": operator.pow,
    "**": operator.pow,
}

OPERATIONS_UNAIRES = {
    "sqrt": math.sqrt,
    "log": math.log10,
    "ln": math.log,
    "abs": abs,
    "!": math.factorial,
}


def convertir(texte):
    """Convertit un texte en nombre, avec un message clair en cas d'échec."""
    try:
        return float(texte.replace(",", "."))
    except ValueError:
        raise FormatInvalide(f"« {texte} » n'est pas un nombre") from None


def calculer(expression):
    """Analyse et calcule une expression. Lève une ErreurCalcul en cas de problème."""
    morceaux = expression.split()

    if len(morceaux) == 2:                               # ex : "sqrt 16"
        nom, valeur = morceaux
        if nom not in OPERATIONS_UNAIRES:
            raise OperateurInconnu(f"Fonction inconnue : {nom}")
        x = convertir(valeur)
        if nom == "!":
            if not x.is_integer():
                raise ErreurCalcul("La factorielle demande un entier")
            x = int(x)
        return OPERATIONS_UNAIRES[nom](x)

    if len(morceaux) == 3:                               # ex : "12 * 4"
        gauche, symbole, droite = morceaux
        if symbole not in OPERATIONS_BINAIRES:
            raise OperateurInconnu(f"Opérateur inconnu : {symbole}")
        a, b = convertir(gauche), convertir(droite)
        return OPERATIONS_BINAIRES[symbole](a, b)

    raise FormatInvalide("Format attendu : 'nombre opérateur nombre' ou 'fonction nombre'")


def sauvegarder(ligne):
    try:
        HISTORIQUE.parent.mkdir(exist_ok=True)
        with open(HISTORIQUE, "a", encoding="utf-8") as f:
            f.write(ligne + "\n")
    except OSError as e:                                  # disque plein, droits insuffisants...
        print(f"  ⚠️  Historique non sauvegardé : {e}")


def afficher_historique():
    try:
        lignes = HISTORIQUE.read_text(encoding="utf-8").splitlines()
    except FileNotFoundError:
        print("  (aucun historique pour l'instant)")
        return
    for ligne in lignes[-10:]:
        print("  " + ligne)


def afficher_aide():
    print("  Opérateurs : " + "  ".join(OPERATIONS_BINAIRES))
    print("  Fonctions  : " + "  ".join(OPERATIONS_UNAIRES))
    print("  Exemples   : 12.5 * 4   |   2 ^ 10   |   sqrt 2   |   ! 5")
    print("  Commandes  : aide, historique, quitter")


def main():
    print("🧮 CALCULATRICE ROBUSTE — tape 'aide' pour l'aide")
    nb_calculs = 0
    try:
        while True:
            expression = input("\n> ").strip().lower()
            if expression in ("quitter", "q", "exit"):
                break
            if expression == "aide":
                afficher_aide()
                continue
            if expression == "historique":
                afficher_historique()
                continue
            if not expression:
                continue

            try:
                resultat = calculer(expression)
            except ZeroDivisionError:
                print("  ❌ Division par zéro impossible")
            except OverflowError:
                print("  ❌ Résultat trop grand")
            except ValueError as e:                       # ex : sqrt d'un nombre négatif
                print(f"  ❌ Erreur mathématique : {e}")
            except ErreurCalcul as e:
                print(f"  ❌ {e}")
            else:                                         # seulement si tout s'est bien passé
                affichage = f"{resultat:g}" if isinstance(resultat, float) else str(resultat)
                print(f"  = {affichage}")
                sauvegarder(f"{expression} = {affichage}")
                nb_calculs += 1
    except (KeyboardInterrupt, EOFError):                 # Ctrl+C ou Ctrl+D
        print("\n  Interruption détectée.")
    finally:
        print(f"👋 Au revoir ! ({nb_calculs} calcul(s) effectué(s))")


if __name__ == "__main__":
    main()

# ---------------------------------------------------------------------------
# 💡 AMÉLIORATIONS POSSIBLES :
#   1. Ajouter une mémoire : "ans" représente le dernier résultat (ex : "ans * 2").
#   2. Ajouter les fonctions sin, cos, tan (en degrés avec math.radians).
#   3. Écrire des tests automatiques pour calculer() avec assert.
# ---------------------------------------------------------------------------
