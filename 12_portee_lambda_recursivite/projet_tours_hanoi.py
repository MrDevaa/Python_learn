"""
PROJET 12 (bis) — LES TOURS DE HANOÏ + EXPLORATEUR DE LABYRINTHE (récursivité)
==============================================================================
1) Tours de Hanoï : déplacer n disques de la tour A à la tour C,
   un disque à la fois, sans jamais poser un grand disque sur un petit.
   La solution récursive tient en 4 lignes !

2) Labyrinthe : trouver un chemin de S (départ) à E (sortie) par exploration récursive.

Notions utilisées : récursivité, cas de base, listes de listes
"""


# ---------------------------------------------------------------------------
# 1. TOURS DE HANOÏ
# ---------------------------------------------------------------------------
def hanoi(n, depart, arrivee, intermediaire, deplacements):
    """Ajoute à `deplacements` la liste des coups pour déplacer n disques."""
    if n == 0:                                   # cas de base : rien à faire
        return
    hanoi(n - 1, depart, intermediaire, arrivee, deplacements)   # 1) on dégage n-1 disques
    deplacements.append((n, depart, arrivee))                   # 2) on bouge le plus grand
    hanoi(n - 1, intermediaire, arrivee, depart, deplacements)   # 3) on remet les n-1 dessus


def afficher_tours(tours, n):
    for niveau in range(n - 1, -1, -1):
        ligne = ""
        for nom in "ABC":
            pile = tours[nom]
            if niveau < len(pile):
                taille = pile[niveau]
                ligne += ("█" * (2 * taille - 1)).center(2 * n + 1)
            else:
                ligne += "|".center(2 * n + 1)
        print(ligne)
    print("".join(nom.center(2 * n + 1) for nom in "ABC"))


def jouer_hanoi(n=3):
    print(f"🗼 TOURS DE HANOÏ avec {n} disques\n")
    tours = {"A": list(range(n, 0, -1)), "B": [], "C": []}
    coups = []
    hanoi(n, "A", "C", "B", coups)
    afficher_tours(tours, n)
    for i, (disque, de, vers) in enumerate(coups, start=1):
        tours[vers].append(tours[de].pop())
        print(f"\nCoup {i} : disque {disque} de {de} vers {vers}")
        afficher_tours(tours, n)
    print(f"\n✅ Résolu en {len(coups)} coups (minimum théorique : 2^{n} - 1 = {2 ** n - 1})")


# ---------------------------------------------------------------------------
# 2. LABYRINTHE
# ---------------------------------------------------------------------------
LABYRINTHE = [
    "##########",
    "#S   #   #",
    "# ## # # #",
    "#  #   # #",
    "## ##### #",
    "#      # #",
    "# #### # #",
    "#    #  E#",
    "##########",
]


def explorer(grille, ligne, col, visites):
    """Renvoie True si on peut atteindre E depuis (ligne, col). Marque le chemin avec '.'."""
    case = grille[ligne][col]
    if case == "E":                              # cas de base : trouvé !
        return True
    if case == "#" or (ligne, col) in visites:   # cas de base : mur ou déjà vu
        return False

    visites.add((ligne, col))
    for dl, dc in ((0, 1), (1, 0), (0, -1), (-1, 0)):   # droite, bas, gauche, haut
        if explorer(grille, ligne + dl, col + dc, visites):
            if case != "S":
                grille[ligne][col] = "."         # on marque le bon chemin en "remontant"
            return True
    return False


def resoudre_labyrinthe():
    print("\n🧩 LABYRINTHE")
    grille = [list(ligne) for ligne in LABYRINTHE]   # on transforme en listes (modifiables)
    depart = next((l, c) for l, ligne in enumerate(grille) for c, v in enumerate(ligne) if v == "S")
    if explorer(grille, *depart, set()):
        print("Chemin trouvé :")
    else:
        print("Aucun chemin !")
    for ligne in grille:
        print("".join(ligne))


if __name__ == "__main__":
    jouer_hanoi(3)
    resoudre_labyrinthe()

# ---------------------------------------------------------------------------
# 💡 AMÉLIORATIONS POSSIBLES :
#   1. Demander le nombre de disques à l'utilisateur (attention, 20 disques = 1 048 575 coups !).
#   2. Laisser le joueur résoudre Hanoï lui-même en vérifiant que ses coups sont valides.
#   3. Trouver le chemin LE PLUS COURT du labyrinthe (parcours en largeur avec une file).
# ---------------------------------------------------------------------------
