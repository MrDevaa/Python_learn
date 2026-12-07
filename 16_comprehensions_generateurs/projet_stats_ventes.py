"""
PROJET 16 — ANALYSE DE VENTES (pipeline de générateurs)
=======================================================
Objectif : générer un gros fichier CSV de ventes fictives, puis l'analyser
ligne par ligne SANS jamais le charger entièrement en mémoire.

C'est exactement comme ça qu'on traite des fichiers de plusieurs Go dans la vraie vie !

Notions utilisées : générateurs (yield), expressions génératrices, compréhensions
                    de liste/dict/set, csv, itertools, Counter
"""

import csv
import itertools
import random
from collections import Counter, defaultdict
from datetime import date, timedelta
from pathlib import Path

FICHIER = Path(__file__).parent / "donnees" / "ventes.csv"
PRODUITS = {"Clavier": 49.9, "Souris": 19.9, "Écran": 189.0, "Casque": 79.0, "Webcam": 59.0, "Câble USB": 9.9}
VILLES = ["Paris", "Lyon", "Marseille", "Lille", "Bordeaux", "Nantes"]


# ---------------------------------------------------------------------------
# 1. GÉNÉRATION DES DONNÉES (un générateur qui produit des lignes)
# ---------------------------------------------------------------------------
def generer_ventes(nb, graine=2026):
    """Produit nb ventes aléatoires, une par une (yield)."""
    rng = random.Random(graine)          # générateur aléatoire reproductible
    debut = date(2026, 1, 1)
    for i in range(1, nb + 1):
        produit = rng.choice(list(PRODUITS))
        yield {
            "id": i,
            "date": (debut + timedelta(days=rng.randint(0, 364))).isoformat(),
            "ville": rng.choice(VILLES),
            "produit": produit,
            "quantite": rng.randint(1, 5),
            "prix_unitaire": PRODUITS[produit],
        }


def ecrire_csv(lignes, chemin):
    chemin.parent.mkdir(exist_ok=True)
    with open(chemin, "w", newline="", encoding="utf-8") as f:
        writer = None
        for ligne in lignes:             # on consomme le générateur au fur et à mesure
            if writer is None:
                writer = csv.DictWriter(f, fieldnames=list(ligne))
                writer.writeheader()
            writer.writerow(ligne)


# ---------------------------------------------------------------------------
# 2. LE PIPELINE DE LECTURE (chaque étape est un générateur)
# ---------------------------------------------------------------------------
def lire_lignes(chemin):
    """Étape 1 : lit le CSV ligne par ligne."""
    with open(chemin, newline="", encoding="utf-8") as f:
        yield from csv.DictReader(f)


def convertir(lignes):
    """Étape 2 : convertit les textes en vrais types et calcule le montant."""
    for l in lignes:
        quantite = int(l["quantite"])
        prix = float(l["prix_unitaire"])
        yield {
            "date": date.fromisoformat(l["date"]),
            "ville": l["ville"],
            "produit": l["produit"],
            "quantite": quantite,
            "montant": round(quantite * prix, 2),
        }


def filtrer_mois(ventes, mois):
    """Étape 3 (optionnelle) : ne garde qu'un mois."""
    return (v for v in ventes if v["date"].month == mois)   # expression génératrice


def ventes(mois=None):
    """Assemble le pipeline. Rien n'est lu tant qu'on ne parcourt pas le résultat !"""
    flux = convertir(lire_lignes(FICHIER))
    return filtrer_mois(flux, mois) if mois else flux


# ---------------------------------------------------------------------------
# 3. LES ANALYSES
# ---------------------------------------------------------------------------
def barre(valeur, maximum, largeur=30):
    return "█" * round(valeur / maximum * largeur)


def main():
    nb = 50_000
    print(f"⚙️  Génération de {nb:,} ventes dans {FICHIER.name}...")
    ecrire_csv(generer_ventes(nb), FICHIER)
    print(f"   Taille du fichier : {FICHIER.stat().st_size / 1024:,.0f} Ko\n")

    # Chiffre d'affaires total : une expression génératrice dans sum()
    ca_total = sum(v["montant"] for v in ventes())
    print(f"💶 Chiffre d'affaires total : {ca_total:,.2f} €")

    # CA par produit (un seul passage sur les données)
    ca_produit = defaultdict(float)
    quantites = Counter()
    for v in ventes():
        ca_produit[v["produit"]] += v["montant"]
        quantites[v["produit"]] += v["quantite"]

    print("\n📦 CA par produit :")
    maxi = max(ca_produit.values())
    for produit, ca in sorted(ca_produit.items(), key=lambda p: p[1], reverse=True):
        print(f"   {produit:<10} {ca:>12,.2f} € {barre(ca, maxi)}")

    print(f"\n🏆 Produit le plus vendu en quantité : {quantites.most_common(1)[0]}")

    # CA par mois (compréhension de dict sur un Counter)
    ca_mois = Counter()
    for v in ventes():
        ca_mois[v["date"].month] += v["montant"]
    noms_mois = ["jan", "fév", "mar", "avr", "mai", "juin", "juil", "août", "sep", "oct", "nov", "déc"]
    print("\n📅 CA par mois :")
    maxi = max(ca_mois.values())
    for m in range(1, 13):
        print(f"   {noms_mois[m - 1]:<5} {ca_mois[m]:>11,.0f} € {barre(ca_mois[m], maxi)}")

    # Analyse ciblée : décembre seulement (filtre dans le pipeline)
    decembre = list(itertools.islice(ventes(mois=12), 3))
    print("\n🎄 Trois premières ventes de décembre :")
    for v in decembre:
        print(f"   {v['date']}  {v['ville']:<10} {v['quantite']} x {v['produit']:<10} = {v['montant']:>7.2f} €")

    # Compréhension de set : villes ayant acheté des écrans en décembre
    villes_ecrans = {v["ville"] for v in ventes(mois=12) if v["produit"] == "Écran"}
    print(f"\n🖥️  Villes ayant acheté des écrans en décembre : {', '.join(sorted(villes_ecrans))}")

    # Meilleure journée
    ca_jour = Counter()
    for v in ventes():
        ca_jour[v["date"]] += v["montant"]
    jour, ca = ca_jour.most_common(1)[0]
    print(f"📈 Meilleure journée : {jour:%d/%m/%Y} avec {ca:,.2f} €")


if __name__ == "__main__":
    main()

# ---------------------------------------------------------------------------
# 💡 AMÉLIORATIONS POSSIBLES :
#   1. Ajouter une analyse par ville et par trimestre.
#   2. Générer 2 millions de lignes : observe que la mémoire utilisée ne bouge presque pas !
#   3. Exporter un rapport de synthèse en JSON (chapitre 14).
# ---------------------------------------------------------------------------
