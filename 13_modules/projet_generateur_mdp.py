"""
PROJET 13 — GÉNÉRATEUR ET ANALYSEUR DE MOTS DE PASSE
====================================================
Objectif :
  1. Générer des mots de passe forts et personnalisables.
  2. Évaluer la force d'un mot de passe saisi.

Notions utilisées : modules string, secrets, math ; fonctions ; if __name__ == "__main__"

🔐 On utilise le module `secrets` et non `random` : `random` est prévisible,
   `secrets` est conçu pour la sécurité (mots de passe, jetons...).
"""

import math
import secrets
import string

MOTS_DICEWARE = [
    "abri", "banane", "cactus", "dauphin", "etoile", "falaise", "girafe", "hibou",
    "igloo", "jardin", "koala", "lune", "mangue", "nuage", "orage", "piano",
    "quartz", "radis", "sabre", "tigre", "ukulele", "volcan", "wagon", "zebre",
]


def generer_mot_de_passe(longueur=16, majuscules=True, chiffres=True, symboles=True):
    """Génère un mot de passe aléatoire contenant au moins un caractère de chaque type demandé."""
    familles = [string.ascii_lowercase]
    if majuscules:
        familles.append(string.ascii_uppercase)
    if chiffres:
        familles.append(string.digits)
    if symboles:
        familles.append("!@#$%&*?-_+=")

    if longueur < len(familles):
        raise ValueError("Longueur trop courte pour inclure tous les types de caractères")

    # Un caractère garanti par famille, puis le reste au hasard
    caracteres = [secrets.choice(f) for f in familles]
    tous = "".join(familles)
    caracteres += [secrets.choice(tous) for _ in range(longueur - len(caracteres))]

    # Mélange sécurisé (on retire les éléments un par un dans un ordre aléatoire)
    melange = []
    while caracteres:
        melange.append(caracteres.pop(secrets.randbelow(len(caracteres))))
    return "".join(melange)


def generer_phrase_de_passe(nb_mots=4, separateur="-"):
    """Génère une phrase de passe facile à retenir, ex : 'Tigre-lune-piano-orage7'."""
    mots = [secrets.choice(MOTS_DICEWARE) for _ in range(nb_mots)]
    mots[0] = mots[0].capitalize()
    return separateur.join(mots) + str(secrets.randbelow(10))


def evaluer_force(mdp):
    """Renvoie (score sur 5, entropie en bits, liste de conseils)."""
    taille_alphabet = 0
    conseils = []
    verifs = [
        (string.ascii_lowercase, 26, "Ajoute des minuscules"),
        (string.ascii_uppercase, 26, "Ajoute des majuscules"),
        (string.digits, 10, "Ajoute des chiffres"),
        (string.punctuation, 32, "Ajoute des symboles"),
    ]
    for famille, taille, conseil in verifs:
        if any(c in famille for c in mdp):
            taille_alphabet += taille
        else:
            conseils.append(conseil)
    if len(mdp) < 12:
        conseils.append("Utilise au moins 12 caractères")

    # Entropie = longueur × log2(taille de l'alphabet) : plus c'est grand, plus c'est dur à deviner
    entropie = len(mdp) * math.log2(taille_alphabet) if taille_alphabet else 0
    score = min(5, int(entropie // 20))
    return score, entropie, conseils


def afficher_evaluation(mdp):
    score, entropie, conseils = evaluer_force(mdp)
    niveaux = ["Très faible", "Faible", "Moyen", "Bon", "Fort", "Excellent"]
    barre = "🟩" * score + "⬜" * (5 - score)
    print(f"  {barre}  {niveaux[score]}  ({entropie:.0f} bits)")
    for c in conseils:
        print(f"   💡 {c}")


def demander_oui_non(question):
    return input(f"{question} (o/n) [o] : ").strip().lower() != "n"


def main():
    while True:
        print("\n🔐 MOTS DE PASSE")
        print("[1] Générer un mot de passe  [2] Générer une phrase de passe  [3] Tester un mot de passe  [0] Quitter")
        choix = input("Choix : ").strip()
        if choix == "1":
            saisie = input("Longueur [16] : ").strip()
            longueur = int(saisie) if saisie.isdigit() else 16
            mdp = generer_mot_de_passe(
                longueur,
                majuscules=demander_oui_non("Majuscules ?"),
                chiffres=demander_oui_non("Chiffres ?"),
                symboles=demander_oui_non("Symboles ?"),
            )
            print(f"\n  ➜ {mdp}")
            afficher_evaluation(mdp)
        elif choix == "2":
            phrase = generer_phrase_de_passe()
            print(f"\n  ➜ {phrase}")
            afficher_evaluation(phrase)
        elif choix == "3":
            afficher_evaluation(input("Mot de passe à tester : "))
        elif choix == "0":
            break


if __name__ == "__main__":
    main()

# ---------------------------------------------------------------------------
# 💡 AMÉLIORATIONS POSSIBLES :
#   1. Générer 5 mots de passe d'un coup et laisser l'utilisateur choisir.
#   2. Refuser les mots de passe trop courants ("123456", "azerty", "password"...).
#   3. Créer un coffre-fort de mots de passe sauvegardé dans un fichier (chapitre 14).
#      ⚠️ Dans la vraie vie, il faudrait le CHIFFRER (bibliothèque "cryptography").
# ---------------------------------------------------------------------------
