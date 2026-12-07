"""
PROJET 20 — PANIER D'ACHAT AVEC MÉTHODES SPÉCIALES 🛒
====================================================
Objectif : un système de panier où les objets s'utilisent naturellement :
    panier += article            ajouter
    len(panier)                  nombre d'articles
    "Café" in panier             recherche
    panier["Café"]               accès par nom
    for ligne in panier          parcours
    panier1 + panier2            fusion
    Prix(10) + Prix(5)           calculs monétaires exacts
    print(panier)                ticket de caisse

Notions utilisées : __init__, __repr__, __str__, __eq__, __lt__, __hash__, __add__,
                    __radd__, __mul__, __iadd__, __len__, __getitem__, __contains__,
                    __iter__, __bool__, total_ordering
"""

from functools import total_ordering


@total_ordering
class Prix:
    """Un montant en euros, stocké en CENTIMES entiers pour éviter les erreurs des float."""

    def __init__(self, euros=0):
        self.centimes = round(euros * 100)

    @classmethod
    def depuis_centimes(cls, centimes):
        p = cls()
        p.centimes = centimes
        return p

    def __add__(self, autre):
        if isinstance(autre, Prix):
            return Prix.depuis_centimes(self.centimes + autre.centimes)
        return NotImplemented

    def __radd__(self, autre):           # pour que sum() fonctionne (sum commence par 0 + ...)
        if autre == 0:
            return self
        return self + autre

    def __sub__(self, autre):
        return Prix.depuis_centimes(self.centimes - autre.centimes)

    def __mul__(self, facteur):          # Prix * quantité ou Prix * 0.8 (remise)
        return Prix.depuis_centimes(round(self.centimes * facteur))

    __rmul__ = __mul__                   # 3 * prix fonctionne aussi

    def __eq__(self, autre):
        return isinstance(autre, Prix) and self.centimes == autre.centimes

    def __lt__(self, autre):
        return self.centimes < autre.centimes

    def __hash__(self):
        return hash(self.centimes)

    def __bool__(self):
        return self.centimes != 0

    def __str__(self):
        return f"{self.centimes / 100:.2f} €".replace(".", ",")

    def __repr__(self):
        return f"Prix({self.centimes / 100})"


class Article:
    def __init__(self, nom, prix, categorie="divers"):
        self.nom = nom
        self.prix = Prix(prix)
        self.categorie = categorie

    def __eq__(self, autre):
        return isinstance(autre, Article) and self.nom == autre.nom

    def __hash__(self):                  # Article utilisable comme clé de dictionnaire
        return hash(self.nom)

    def __repr__(self):
        return f"Article({self.nom!r}, {self.prix.centimes / 100})"


class Panier:
    def __init__(self, proprietaire):
        self.proprietaire = proprietaire
        self._lignes = {}                # Article -> quantité
        self.remise = 0.0                # 0.1 = 10 %

    # --- Ajouter / retirer -------------------------------------------------------
    def ajouter(self, article, quantite=1):
        self._lignes[article] = self._lignes.get(article, 0) + quantite
        return self

    def __iadd__(self, article):         # panier += article
        return self.ajouter(article)

    def retirer(self, nom, quantite=1):
        article = self._trouver(nom)
        self._lignes[article] -= quantite
        if self._lignes[article] <= 0:
            del self._lignes[article]

    def _trouver(self, nom):
        for article in self._lignes:
            if article.nom.lower() == nom.lower():
                return article
        raise KeyError(f"« {nom} » n'est pas dans le panier")

    # --- Comportement de conteneur ---------------------------------------------
    def __len__(self):                   # nombre total d'unités
        return sum(self._lignes.values())

    def __contains__(self, nom):
        return any(a.nom.lower() == nom.lower() for a in self._lignes)

    def __getitem__(self, nom):          # panier["Café"] -> quantité
        return self._lignes[self._trouver(nom)]

    def __iter__(self):                  # for article, quantite in panier
        return iter(sorted(self._lignes.items(), key=lambda p: p[0].nom))

    def __bool__(self):
        return bool(self._lignes)

    # --- Calculs --------------------------------------------------------------------
    @property
    def sous_total(self):
        return sum((a.prix * q for a, q in self._lignes.items()), Prix(0))

    @property
    def total(self):
        return self.sous_total * (1 - self.remise)

    def __add__(self, autre):            # fusion de deux paniers
        fusion = Panier(f"{self.proprietaire} & {autre.proprietaire}")
        for article, q in list(self) + list(autre):
            fusion.ajouter(article, q)
        return fusion

    # --- Affichage ----------------------------------------------------------------
    def __repr__(self):
        return f"Panier({self.proprietaire!r}, {len(self)} articles, total={self.total})"

    def __str__(self):
        if not self:
            return f"🛒 Panier de {self.proprietaire} : vide"
        lignes = [f"🧾 TICKET — {self.proprietaire}", "-" * 44]
        for article, q in self:
            lignes.append(f"{article.nom:<20} {q:>3} x {str(article.prix):>8} = {str(article.prix * q):>9}")
        lignes.append("-" * 44)
        lignes.append(f"{'Sous-total':<35}{str(self.sous_total):>9}")
        if self.remise:
            lignes.append(f"{f'Remise {self.remise:.0%}':<35}{'-' + str(self.sous_total - self.total):>9}")
        lignes.append(f"{'TOTAL':<35}{str(self.total):>9}")
        return "\n".join(lignes)


CATALOGUE = [
    Article("Café en grains", 8.90, "épicerie"),
    Article("Thé vert", 4.50, "épicerie"),
    Article("Tasse", 6.00, "vaisselle"),
    Article("Chocolat noir", 2.35, "épicerie"),
    Article("Théière", 24.99, "vaisselle"),
]


def demo():
    print("=" * 50, "\nDÉMONSTRATION DES MÉTHODES SPÉCIALES\n" + "=" * 50)
    print("0.1 + 0.2 en float :", 0.1 + 0.2, "| avec Prix :", Prix(0.1) + Prix(0.2))
    print("sum() de prix      :", sum([Prix(1.10), Prix(2.20), Prix(3.30)]))
    print("Le plus cher       :", max(a.prix for a in CATALOGUE))

    alice = Panier("Alice")
    alice += CATALOGUE[0]
    alice += CATALOGUE[0]
    alice.ajouter(CATALOGUE[3], 3)
    bob = Panier("Bob").ajouter(CATALOGUE[1]).ajouter(CATALOGUE[2], 2).ajouter(CATALOGUE[0])

    print("\nrepr :", repr(alice))
    print("len(alice) =", len(alice), "| 'Tasse' in alice ?", "Tasse" in alice,
          "| alice['Café en grains'] =", alice["Café en grains"])
    commun = alice + bob
    commun.remise = 0.10
    print()
    print(commun)


def main():
    demo()
    panier = Panier(input("\nTon prénom : ").strip().title() or "Client")
    while True:
        print("\n📦 CATALOGUE")
        for i, a in enumerate(CATALOGUE, start=1):
            print(f"  {i}. {a.nom:<18} {str(a.prix):>9}")
        print(f"\n{repr(panier)}")
        print("[n°] ajouter  [r] retirer  [c] code promo  [t] ticket  [q] payer et quitter")
        choix = input("> ").strip().lower()
        if choix.isdigit() and 1 <= int(choix) <= len(CATALOGUE):
            panier += CATALOGUE[int(choix) - 1]
        elif choix == "r":
            try:
                panier.retirer(input("Nom de l'article : "))
            except KeyError as e:
                print(f"  ❌ {e.args[0]}")
        elif choix == "c":
            if input("Code : ").strip().upper() == "PYTHON20":
                panier.remise = 0.20
                print("  🎉 -20 % appliqués !")
            else:
                print("  ❌ Code invalide")
        elif choix == "t":
            print(panier)
        elif choix == "q":
            print(panier)
            print("\n💳 Merci pour vos achats !")
            break


if __name__ == "__main__":
    main()

# ---------------------------------------------------------------------------
# 💡 AMÉLIORATIONS POSSIBLES :
#   1. Ajouter une méthode spéciale __sub__ au Panier pour retirer un article (panier -= article).
#   2. Grouper le ticket par catégorie (itertools.groupby).
#   3. Ajouter un stock au catalogue et refuser l'ajout si le stock est épuisé.
# ---------------------------------------------------------------------------
