"""
PROJET 12 — CLASSEMENT D'UN TOURNOI (type NBA)
==============================================
Objectif : à partir de résultats de matchs, calculer et afficher le classement
des équipes, avec plusieurs critères de tri.

Notions utilisées : lambda, sorted(key=...) multi-critères, max(key=...),
                    filter/map, closures, fonctions
"""

MATCHS = [
    # (équipe domicile, score, équipe extérieur, score)
    ("Lakers", 110, "Celtics", 105),
    ("Bulls", 98, "Lakers", 102),
    ("Celtics", 120, "Bulls", 95),
    ("Warriors", 115, "Lakers", 115),   # (match nul pour l'exemple)
    ("Warriors", 101, "Celtics", 99),
    ("Bulls", 108, "Warriors", 104),
    ("Celtics", 111, "Lakers", 100),
    ("Warriors", 99, "Bulls", 97),
]

POINTS_VICTOIRE, POINTS_NUL, POINTS_DEFAITE = 3, 1, 0


def creer_stats_vides():
    return {"joues": 0, "victoires": 0, "nuls": 0, "defaites": 0, "pour": 0, "contre": 0, "points": 0}


def enregistrer(stats, equipe, marques, encaisses):
    """Met à jour les statistiques d'une équipe après un match."""
    s = stats.setdefault(equipe, creer_stats_vides())
    s["joues"] += 1
    s["pour"] += marques
    s["contre"] += encaisses
    if marques > encaisses:
        s["victoires"] += 1
        s["points"] += POINTS_VICTOIRE
    elif marques == encaisses:
        s["nuls"] += 1
        s["points"] += POINTS_NUL
    else:
        s["defaites"] += 1
        s["points"] += POINTS_DEFAITE


def calculer_classement(matchs):
    stats = {}
    for dom, score_dom, ext, score_ext in matchs:
        enregistrer(stats, dom, score_dom, score_ext)
        enregistrer(stats, ext, score_ext, score_dom)
    # Tri multi-critères : points (desc), puis différence (desc), puis nom (asc)
    return sorted(
        stats.items(),
        key=lambda paire: (-paire[1]["points"], -(paire[1]["pour"] - paire[1]["contre"]), paire[0]),
    )


def afficher_classement(classement):
    print(f"{'#':<3}{'Équipe':<10}{'J':>3}{'V':>3}{'N':>3}{'D':>3}{'Pour':>6}{'Contre':>8}{'Diff':>6}{'Pts':>5}")
    print("-" * 50)
    for rang, (equipe, s) in enumerate(classement, start=1):
        diff = s["pour"] - s["contre"]
        print(f"{rang:<3}{equipe:<10}{s['joues']:>3}{s['victoires']:>3}{s['nuls']:>3}"
              f"{s['defaites']:>3}{s['pour']:>6}{s['contre']:>8}{diff:>+6}{s['points']:>5}")


def creer_filtre_equipe(nom):
    """Closure : renvoie une fonction qui teste si un match concerne l'équipe `nom`."""
    return lambda match: nom in (match[0], match[2])


def main():
    print("🏀 CLASSEMENT DU TOURNOI\n")
    classement = calculer_classement(MATCHS)
    afficher_classement(classement)

    # Quelques statistiques avec max / key
    meilleure_attaque = max(classement, key=lambda p: p[1]["pour"])
    meilleure_defense = min(classement, key=lambda p: p[1]["contre"])
    plus_gros_ecart = max(MATCHS, key=lambda m: abs(m[1] - m[3]))
    print(f"\n🔥 Meilleure attaque : {meilleure_attaque[0]} ({meilleure_attaque[1]['pour']} pts)")
    print(f"🛡️  Meilleure défense : {meilleure_defense[0]} ({meilleure_defense[1]['contre']} pts encaissés)")
    print(f"💥 Plus gros écart  : {plus_gros_ecart[0]} {plus_gros_ecart[1]}-{plus_gros_ecart[3]} {plus_gros_ecart[2]}")

    # filter + closure : les matchs d'une équipe
    equipe = "Lakers"
    print(f"\n📅 Matchs des {equipe} :")
    for dom, sd, ext, se in filter(creer_filtre_equipe(equipe), MATCHS):
        print(f"   {dom:>9} {sd:>3} - {se:<3} {ext}")

    # map : total de points marqués par match
    totaux = list(map(lambda m: m[1] + m[3], MATCHS))
    print(f"\n📈 Moyenne de points par match : {sum(totaux) / len(totaux):.1f}")


if __name__ == "__main__":
    main()

# ---------------------------------------------------------------------------
# 💡 AMÉLIORATIONS POSSIBLES :
#   1. Permettre à l'utilisateur d'ajouter un résultat de match.
#   2. Afficher la "forme" des 3 derniers matchs (ex: V V D).
#   3. Lire les matchs depuis un fichier CSV (chapitre 14).
# ---------------------------------------------------------------------------
