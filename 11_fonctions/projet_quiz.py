"""
PROJET 11 — QUIZ DE CULTURE GÉNÉRALE
====================================
Objectif : un quiz à choix multiples bien découpé en fonctions.
Regarde comment main() se lit presque comme une phrase grâce aux fonctions !

Notions utilisées : fonctions, paramètres, return, valeurs par défaut,
                    annotations de type, docstrings, if __name__ == "__main__"
"""

import random

QUESTIONS = [
    {
        "question": "Qui a créé Python ?",
        "choix": ["Guido van Rossum", "Linus Torvalds", "Bill Gates", "Ada Lovelace"],
        "reponse": "Guido van Rossum",
    },
    {
        "question": "Que renvoie len('Python') ?",
        "choix": ["5", "6", "7", "Une erreur"],
        "reponse": "6",
    },
    {
        "question": "Quel type est immuable ?",
        "choix": ["list", "dict", "set", "tuple"],
        "reponse": "tuple",
    },
    {
        "question": "Que vaut 7 // 2 ?",
        "choix": ["3.5", "3", "4", "1"],
        "reponse": "3",
    },
    {
        "question": "Quel mot-clé définit une fonction ?",
        "choix": ["func", "function", "def", "lambda"],
        "reponse": "def",
    },
]


def afficher_titre(titre: str, largeur: int = 40) -> None:
    """Affiche un titre encadré."""
    print("=" * largeur)
    print(titre.center(largeur))
    print("=" * largeur)


def demander_choix(nb_choix: int) -> int:
    """Demande un numéro entre 1 et nb_choix jusqu'à ce que la saisie soit valide.
    Renvoie l'INDEX correspondant (0 à nb_choix - 1)."""
    while True:
        saisie = input(f"Ta réponse (1-{nb_choix}) : ").strip()
        if saisie.isdigit() and 1 <= int(saisie) <= nb_choix:
            return int(saisie) - 1
        print("  ⚠️  Réponse invalide.")


def poser_question(numero: int, q: dict) -> bool:
    """Pose une question et renvoie True si la réponse est correcte."""
    print(f"\n❓ Question {numero} : {q['question']}")
    choix = q["choix"][:]               # copie pour ne pas mélanger l'original
    random.shuffle(choix)
    for i, c in enumerate(choix, start=1):
        print(f"   {i}. {c}")

    reponse = choix[demander_choix(len(choix))]
    if reponse == q["reponse"]:
        print("   ✅ Bonne réponse !")
        return True
    print(f"   ❌ Faux ! La réponse était : {q['reponse']}")
    return False


def calculer_mention(score: int, total: int) -> str:
    """Renvoie un commentaire selon le pourcentage de bonnes réponses."""
    pourcentage = score / total
    if pourcentage == 1:
        return "🏆 Parfait, tu es un expert !"
    if pourcentage >= 0.6:
        return "👍 Bien joué !"
    return "📚 Relis les chapitres et réessaie !"


def jouer(questions: list[dict], nb_questions: int = 5) -> int:
    """Joue une partie et renvoie le score."""
    selection = random.sample(questions, min(nb_questions, len(questions)))
    score = 0
    for numero, q in enumerate(selection, start=1):
        if poser_question(numero, q):
            score += 1
    return score


def main() -> None:
    afficher_titre("🐍 QUIZ PYTHON 🐍")
    total = len(QUESTIONS)
    score = jouer(QUESTIONS, total)
    print()
    afficher_titre(f"Score : {score}/{total}")
    print(calculer_mention(score, total))


if __name__ == "__main__":
    main()

# ---------------------------------------------------------------------------
# 💡 AMÉLIORATIONS POSSIBLES :
#   1. Ajouter un chronomètre (module time, chapitre 13) et des points bonus si on répond vite.
#   2. Charger les questions depuis un fichier JSON (chapitre 14).
#   3. Ajouter des catégories (Python, Géographie...) et laisser le joueur choisir.
# ---------------------------------------------------------------------------
