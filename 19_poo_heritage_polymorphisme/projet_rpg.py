"""
PROJET 19 — MINI RPG AU TOUR PAR TOUR ⚔️
=======================================
Objectif : choisir une classe de héros (Guerrier, Mage, Archer) et affronter
une série de monstres. Chaque classe a sa propre attaque spéciale.

Notions utilisées :
  - héritage : Guerrier, Mage, Archer héritent de Heros, qui hérite de Personnage
  - redéfinition de méthodes + super()
  - polymorphisme : heros.attaque_speciale(cible) fait quelque chose de différent selon la classe
  - composition : un héros A UN inventaire (liste d'objets Potion)
"""

import random


# ---------------------------------------------------------------------------
# CLASSE DE BASE
# ---------------------------------------------------------------------------
class Personnage:
    def __init__(self, nom, pv, attaque, defense):
        self.nom = nom
        self.pv_max = pv
        self.pv = pv
        self.attaque = attaque
        self.defense = defense

    @property
    def est_vivant(self):
        return self.pv > 0

    def subir(self, degats):
        degats_reels = max(1, degats - self.defense)
        self.pv = max(0, self.pv - degats_reels)
        return degats_reels

    def attaquer(self, cible):
        degats = random.randint(self.attaque - 2, self.attaque + 2)
        reels = cible.subir(degats)
        print(f"  🗡️  {self.nom} attaque {cible.nom} : -{reels} PV")

    def barre_vie(self):
        plein = round(self.pv / self.pv_max * 20)
        return f"{self.nom:<16} [{'█' * plein}{'░' * (20 - plein)}] {self.pv:>3}/{self.pv_max}"


# ---------------------------------------------------------------------------
# OBJETS (composition)
# ---------------------------------------------------------------------------
class Potion:
    def __init__(self, nom="Potion de soin", soin=30):
        self.nom = nom
        self.soin = soin

    def utiliser(self, cible):
        avant = cible.pv
        cible.pv = min(cible.pv_max, cible.pv + self.soin)
        print(f"  🧪 {cible.nom} boit une {self.nom} : +{cible.pv - avant} PV")


# ---------------------------------------------------------------------------
# HÉROS (héritage à plusieurs niveaux)
# ---------------------------------------------------------------------------
class Heros(Personnage):
    def __init__(self, nom, pv, attaque, defense):
        super().__init__(nom, pv, attaque, defense)
        self.niveau = 1
        self.xp = 0
        self.inventaire = [Potion(), Potion()]      # composition : le héros A DES potions
        self.charge_speciale = 0                    # l'attaque spéciale se recharge

    def gagner_xp(self, points):
        self.xp += points
        print(f"  ✨ +{points} XP")
        while self.xp >= self.niveau * 50:
            self.xp -= self.niveau * 50
            self.monter_niveau()

    def monter_niveau(self):
        self.niveau += 1
        self.pv_max += 15
        self.pv = self.pv_max
        self.attaque += 3
        self.defense += 1
        print(f"  🆙 {self.nom} passe niveau {self.niveau} ! PV, attaque et défense augmentent.")

    def attaquer(self, cible):
        super().attaquer(cible)                     # attaque normale du parent...
        self.charge_speciale = min(3, self.charge_speciale + 1)   # ...+ recharge de la spéciale

    def attaque_speciale(self, cible):
        """À redéfinir dans chaque classe de héros (polymorphisme)."""
        raise NotImplementedError

    def boire_potion(self):
        if not self.inventaire:
            print("  ❌ Plus de potions !")
            return False
        self.inventaire.pop().utiliser(self)
        return True


class Guerrier(Heros):
    def __init__(self, nom):
        super().__init__(nom, pv=120, attaque=14, defense=6)

    def attaque_speciale(self, cible):
        print(f"  💥 {self.nom} utilise COUP DE BOUCLIER : dégâts doublés !")
        reels = cible.subir(self.attaque * 2)
        print(f"     {cible.nom} perd {reels} PV")


class Mage(Heros):
    def __init__(self, nom):
        super().__init__(nom, pv=80, attaque=10, defense=2)

    def attaque_speciale(self, cible):
        print(f"  🔥 {self.nom} lance BOULE DE FEU : ignore la défense et soigne un peu !")
        cible.pv = max(0, cible.pv - self.attaque * 3)       # ignore la défense
        self.pv = min(self.pv_max, self.pv + 10)
        print(f"     {cible.nom} perd {self.attaque * 3} PV, {self.nom} récupère 10 PV")


class Archer(Heros):
    def __init__(self, nom):
        super().__init__(nom, pv=95, attaque=12, defense=3)

    def attaque_speciale(self, cible):
        print(f"  🏹 {self.nom} utilise PLUIE DE FLÈCHES : 3 tirs !")
        for _ in range(3):
            if cible.est_vivant:
                super().attaquer(cible)    # réutilise l'attaque normale (Heros.attaquer)
        self.charge_speciale = 0           # super().attaquer a rechargé la jauge : on la vide


# ---------------------------------------------------------------------------
# MONSTRES
# ---------------------------------------------------------------------------
class Monstre(Personnage):
    def __init__(self, nom, pv, attaque, defense, xp):
        super().__init__(nom, pv, attaque, defense)
        self.xp_donnee = xp

    def jouer_tour(self, heros):
        self.attaquer(heros)


class Gobelin(Monstre):
    def __init__(self):
        super().__init__("Gobelin", pv=40, attaque=9, defense=1, xp=30)


class Troll(Monstre):
    def __init__(self):
        super().__init__("Troll", pv=90, attaque=13, defense=4, xp=60)

    def jouer_tour(self, heros):                    # redéfinition : le troll se régénère
        if self.pv < self.pv_max // 2 and random.random() < 0.3:
            self.pv += 15
            print(f"  🩹 {self.nom} se régénère : +15 PV")
        else:
            super().jouer_tour(heros)


class Dragon(Monstre):
    def __init__(self):
        super().__init__("Dragon", pv=160, attaque=16, defense=5, xp=200)

    def jouer_tour(self, heros):                    # redéfinition : souffle de feu
        if random.random() < 0.25:
            print(f"  🐉 {self.nom} crache du FEU !")
            reels = heros.subir(self.attaque + 10)
            print(f"     {heros.nom} perd {reels} PV")
        else:
            super().jouer_tour(heros)


# ---------------------------------------------------------------------------
# DÉROULEMENT DU JEU
# ---------------------------------------------------------------------------
def creer_heros():
    classes = {"1": Guerrier, "2": Mage, "3": Archer}
    print("Choisis ta classe : [1] Guerrier 🛡️   [2] Mage 🔮   [3] Archer 🏹")
    choix = input("> ").strip()
    classe = classes.get(choix, Guerrier)
    nom = input("Nom de ton héros : ").strip().title() or "Héros"
    return classe(nom)                              # on instancie la classe choisie


def combat(heros, monstre):
    print(f"\n{'=' * 50}\n⚔️  Un {monstre.nom} sauvage apparaît !\n{'=' * 50}")
    while heros.est_vivant and monstre.est_vivant:
        print(f"\n  {heros.barre_vie()}\n  {monstre.barre_vie()}")
        special_pret = heros.charge_speciale >= 3
        print(f"  [1] Attaquer  [2] Spéciale {'✅' if special_pret else f'({heros.charge_speciale}/3)'}"
              f"  [3] Potion ({len(heros.inventaire)})")
        choix = input("  > ").strip()

        if choix == "2" and special_pret:
            heros.attaque_speciale(monstre)         # POLYMORPHISME : dépend de la classe du héros
            heros.charge_speciale = 0
        elif choix == "3":
            if not heros.boire_potion():
                continue
        else:
            heros.attaquer(monstre)

        if monstre.est_vivant:
            monstre.jouer_tour(heros)               # POLYMORPHISME : chaque monstre a sa tactique

    if heros.est_vivant:
        print(f"\n  🏆 {monstre.nom} est vaincu !")
        heros.gagner_xp(monstre.xp_donnee)
        if random.random() < 0.5:
            heros.inventaire.append(Potion())
            print("  🎁 Tu trouves une potion !")
        return True
    print(f"\n  💀 {heros.nom} est tombé au combat...")
    return False


def main():
    print("🐉 LA QUÊTE DU DRAGON 🐉\n")
    heros = creer_heros()
    print(f"\nBienvenue {heros.nom}, {type(heros).__name__} de niveau {heros.niveau} !")

    vagues = [Gobelin(), Gobelin(), Troll(), Gobelin(), Troll(), Dragon()]
    for monstre in vagues:
        if not combat(heros, monstre):
            print("\nGAME OVER")
            return
    print(f"\n👑 VICTOIRE ! {heros.nom} a vaincu le dragon au niveau {heros.niveau} !")


if __name__ == "__main__":
    main()

# ---------------------------------------------------------------------------
# 💡 AMÉLIORATIONS POSSIBLES :
#   1. Créer une nouvelle classe de héros (Voleur avec une chance d'esquive).
#   2. Créer une classe Arme (composition) qui modifie l'attaque.
#   3. Ajouter une boutique entre les combats pour acheter des potions avec de l'or.
#   4. Sauvegarder la partie en JSON (chapitre 14).
# ---------------------------------------------------------------------------
