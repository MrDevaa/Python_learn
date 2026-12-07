"""
PROJET 21 — GESTION D'UN PARKING 🅿️
==================================
Objectif : gérer un parking à plusieurs niveaux avec différents types de places
et de véhicules, et calculer les tarifs selon la durée.

Notions utilisées :
  - Enum           : TypeVehicule, TaillePlace
  - ABC            : Vehicule (abstraite) -> Moto, Voiture, Camionnette
  - dataclass      : Place, Ticket (frozen pour le ticket)
  - composition    : Parking A DES Niveaux qui ONT DES Places
  - polymorphisme  : chaque véhicule dit quelles tailles de place lui conviennent
  - injection de dépendance : la stratégie de tarification est donnée au parking
"""

import random
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import datetime, timedelta
from enum import Enum


# ---------------------------------------------------------------------------
# ÉNUMÉRATIONS
# ---------------------------------------------------------------------------
class TaillePlace(Enum):
    PETITE = 1       # motos
    NORMALE = 2      # voitures
    GRANDE = 3       # camionnettes

    def __str__(self):
        return self.name.lower()


# ---------------------------------------------------------------------------
# VÉHICULES (classe abstraite + sous-classes)
# ---------------------------------------------------------------------------
class Vehicule(ABC):
    icone = "🚗"

    def __init__(self, immatriculation: str):
        self.immatriculation = immatriculation.upper()

    @property
    @abstractmethod
    def taille_min(self) -> TaillePlace:
        """La plus petite place dans laquelle le véhicule rentre."""

    def peut_se_garer(self, taille: TaillePlace) -> bool:
        return taille.value >= self.taille_min.value

    def __str__(self):
        return f"{self.icone} {type(self).__name__} {self.immatriculation}"


class Moto(Vehicule):
    icone = "🏍️"
    taille_min = TaillePlace.PETITE       # un attribut de classe suffit à remplir le "contrat"


class Voiture(Vehicule):
    icone = "🚗"
    taille_min = TaillePlace.NORMALE


class Camionnette(Vehicule):
    icone = "🚐"
    taille_min = TaillePlace.GRANDE


# ---------------------------------------------------------------------------
# TARIFICATION (stratégies interchangeables)
# ---------------------------------------------------------------------------
class Tarification(ABC):
    @abstractmethod
    def calculer(self, vehicule: Vehicule, duree: timedelta) -> float: ...


class TarifStandard(Tarification):
    """1er quart d'heure gratuit, puis prix à l'heure entamée selon le véhicule."""
    PRIX_HEURE = {Moto: 1.0, Voiture: 2.5, Camionnette: 4.0}

    def calculer(self, vehicule, duree):
        minutes = duree.total_seconds() / 60
        if minutes <= 15:
            return 0.0
        heures = -(-minutes // 60)                     # arrondi à l'heure supérieure
        return min(heures * self.PRIX_HEURE[type(vehicule)], 30.0)   # plafond journalier


class TarifWeekend(TarifStandard):
    def calculer(self, vehicule, duree):
        return round(super().calculer(vehicule, duree) * 0.5, 2)     # -50 %


# ---------------------------------------------------------------------------
# DONNÉES (dataclasses)
# ---------------------------------------------------------------------------
@dataclass
class Place:
    numero: str
    taille: TaillePlace
    vehicule: Vehicule | None = None

    @property
    def libre(self) -> bool:
        return self.vehicule is None

    def symbole(self):
        if self.libre:
            return {TaillePlace.PETITE: "·", TaillePlace.NORMALE: "□", TaillePlace.GRANDE: "▭"}[self.taille]
        return self.vehicule.icone


@dataclass(frozen=True)
class Ticket:
    immatriculation: str
    place: str
    entree: datetime


@dataclass
class Niveau:
    nom: str
    places: list[Place] = field(default_factory=list)

    @classmethod
    def creer(cls, nom, petites, normales, grandes):
        niveau = cls(nom)
        compteur = 1
        for taille, nombre in ((TaillePlace.PETITE, petites), (TaillePlace.NORMALE, normales), (TaillePlace.GRANDE, grandes)):
            for _ in range(nombre):
                niveau.places.append(Place(f"{nom}{compteur:02d}", taille))
                compteur += 1
        return niveau

    def places_libres(self):
        return [p for p in self.places if p.libre]


# ---------------------------------------------------------------------------
# LE PARKING (composition de tout le reste)
# ---------------------------------------------------------------------------
class ParkingComplet(Exception):
    pass


class Parking:
    def __init__(self, nom: str, niveaux: list[Niveau], tarification: Tarification):
        self.nom = nom
        self.niveaux = niveaux
        self.tarification = tarification          # injection de dépendance
        self.tickets: dict[str, Ticket] = {}
        self.recette = 0.0

    def _toutes_les_places(self):
        for niveau in self.niveaux:
            yield from niveau.places

    def trouver_place(self, vehicule: Vehicule) -> Place:
        # On cherche la plus PETITE place compatible pour ne pas gâcher les grandes
        compatibles = [p for p in self._toutes_les_places() if p.libre and vehicule.peut_se_garer(p.taille)]
        if not compatibles:
            raise ParkingComplet(f"Aucune place disponible pour {vehicule}")
        return min(compatibles, key=lambda p: p.taille.value)

    def entrer(self, vehicule: Vehicule, heure: datetime | None = None) -> Ticket:
        if vehicule.immatriculation in self.tickets:
            raise ValueError(f"{vehicule.immatriculation} est déjà dans le parking")
        place = self.trouver_place(vehicule)
        place.vehicule = vehicule
        ticket = Ticket(vehicule.immatriculation, place.numero, heure or datetime.now())
        self.tickets[vehicule.immatriculation] = ticket
        return ticket

    def sortir(self, immatriculation: str, heure: datetime | None = None) -> tuple[Vehicule, float, timedelta]:
        ticket = self.tickets.pop(immatriculation.upper(), None)
        if ticket is None:
            raise KeyError(f"Aucun véhicule {immatriculation.upper()} dans le parking")
        place = next(p for p in self._toutes_les_places() if p.numero == ticket.place)
        vehicule, place.vehicule = place.vehicule, None
        duree = (heure or datetime.now()) - ticket.entree
        prix = self.tarification.calculer(vehicule, duree)
        self.recette += prix
        return vehicule, prix, duree

    def taux_occupation(self):
        places = list(self._toutes_les_places())
        return sum(not p.libre for p in places) / len(places)

    def afficher(self):
        print(f"\n🅿️  {self.nom} — occupation {self.taux_occupation():.0%} — recette {self.recette:.2f} €"
              f" — tarif : {type(self.tarification).__name__}")
        for niveau in self.niveaux:
            print(f"  {niveau.nom:<3} {' '.join(p.symbole() for p in niveau.places)}"
                  f"   ({len(niveau.places_libres())} libres)")
        print("  Légende : · petite  □ normale  ▭ grande")


# ---------------------------------------------------------------------------
# PROGRAMME
# ---------------------------------------------------------------------------
TYPES = {"m": Moto, "v": Voiture, "c": Camionnette}


def immatriculation_aleatoire():
    lettres = "ABCDEFGHJKLMNPQRSTVWXYZ"
    return f"{random.choice(lettres)}{random.choice(lettres)}-{random.randint(100, 999)}-{random.choice(lettres)}{random.choice(lettres)}"


def main():
    parking = Parking(
        "Parking Central",
        [Niveau.creer("A", petites=4, normales=8, grandes=2), Niveau.creer("B", petites=2, normales=10, grandes=1)],
        TarifStandard(),
    )

    # Quelques véhicules déjà présents, entrés il y a un moment
    for _ in range(10):
        classe = random.choice(list(TYPES.values()))
        try:
            parking.entrer(classe(immatriculation_aleatoire()), datetime.now() - timedelta(minutes=random.randint(5, 300)))
        except ParkingComplet:
            pass                      # plus de place de ce type : on passe au véhicule suivant

    while True:
        parking.afficher()
        print("\n[1] Entrée  [2] Sortie  [3] Liste des véhicules  [4] Changer de tarif  [0] Quitter")
        choix = input("Choix : ").strip()
        try:
            if choix == "1":
                type_v = input("Type : (m)oto, (v)oiture, (c)amionnette : ").strip().lower()
                immat = input("Immatriculation (Entrée = aléatoire) : ").strip() or immatriculation_aleatoire()
                vehicule = TYPES.get(type_v, Voiture)(immat)
                ticket = parking.entrer(vehicule)
                print(f"  🎫 {vehicule} → place {ticket.place} à {ticket.entree:%H:%M}")
            elif choix == "2":
                immat = input("Immatriculation : ").strip()
                minutes = input("Simuler une durée en minutes (Entrée = réelle) : ").strip()
                heure = None
                if minutes.isdigit():
                    heure = parking.tickets[immat.upper()].entree + timedelta(minutes=int(minutes))
                vehicule, prix, duree = parking.sortir(immat, heure)
                h, m = divmod(int(duree.total_seconds() // 60), 60)
                print(f"  👋 {vehicule} sort après {h}h{m:02d} → à payer : {prix:.2f} €")
            elif choix == "3":
                for t in sorted(parking.tickets.values(), key=lambda t: t.place):
                    print(f"  {t.place}  {t.immatriculation}  depuis {t.entree:%H:%M}")
            elif choix == "4":
                weekend = isinstance(parking.tarification, TarifWeekend)
                parking.tarification = TarifStandard() if weekend else TarifWeekend()
                print(f"  💶 Nouveau tarif : {type(parking.tarification).__name__}")
            elif choix == "0":
                break
        except (ParkingComplet, ValueError) as e:
            print(f"  ❌ {e}")
        except KeyError as e:
            print(f"  ❌ {e.args[0]}")


if __name__ == "__main__":
    main()

# ---------------------------------------------------------------------------
# 💡 AMÉLIORATIONS POSSIBLES :
#   1. Ajouter des places pour véhicules électriques avec borne de recharge (nouvel Enum + tarif).
#   2. Ajouter des abonnés (dataclass Abonne) qui ne paient pas.
#   3. Sauvegarder l'état du parking en JSON (attention : il faut convertir Enum et datetime !).
# ---------------------------------------------------------------------------
