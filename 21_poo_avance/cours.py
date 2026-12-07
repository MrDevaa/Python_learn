"""
CHAPITRE 21 — POO (5/5) : POO AVANCÉE ET MODERNE
================================================

Ce que tu vas apprendre :
  1. Les dataclasses : des classes sans code répétitif
  2. Les énumérations (Enum) : des choix fixes et nommés
  3. Les classes abstraites (ABC) : imposer un "contrat" aux sous-classes
  4. Les Protocol : le duck typing vérifiable
  5. La composition en pratique
  6. __slots__ et les objets immuables
  7. Les principes SOLID (en bref)
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from enum import Enum, auto
from typing import Protocol

# ---------------------------------------------------------------------------
# 1. LES DATACLASSES (Python 3.7+)
# ---------------------------------------------------------------------------
# Beaucoup de classes servent surtout à STOCKER des données. Écrire __init__,
# __repr__ et __eq__ à la main est répétitif. @dataclass les génère pour toi !

# Version "à la main" :
class PointClassique:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def __repr__(self):
        return f"PointClassique(x={self.x}, y={self.y})"
    def __eq__(self, autre):
        return (self.x, self.y) == (autre.x, autre.y)

# Version dataclass : EXACTEMENT le même résultat en 3 lignes
@dataclass
class Point:
    x: float                  # les annotations de type définissent les champs
    y: float

p = Point(3, 4)
print(p)                      # Point(x=3, y=4)  -> __repr__ automatique
print(p == Point(3, 4))       # True             -> __eq__ automatique
p.x = 10                      # modifiable
print(p)

# Valeurs par défaut, champs calculés, méthodes : tout fonctionne normalement
@dataclass
class Etudiant:
    nom: str
    age: int
    notes: list[float] = field(default_factory=list)   # ⚠️ jamais notes: list = [] (piège du chap. 11)
    actif: bool = True

    @property
    def moyenne(self) -> float:
        return sum(self.notes) / len(self.notes) if self.notes else 0.0

    def __post_init__(self):          # appelé juste après le __init__ généré : idéal pour valider
        if self.age < 0:
            raise ValueError("L'âge ne peut pas être négatif")

e = Etudiant("Alice", 20, [15, 17])
e.notes.append(12)
print(e, "-> moyenne", round(e.moyenne, 2))

# Options utiles :
#   @dataclass(frozen=True)  -> objet IMMUABLE (et donc hashable : clé de dict / set)
#   @dataclass(order=True)   -> génère <, <=, >, >= (compare les champs dans l'ordre)
@dataclass(frozen=True, order=True)
class Carte:
    valeur: int
    couleur: str

c = Carte(12, "♥")
# c.valeur = 1               # ❌ FrozenInstanceError
print(sorted([Carte(5, "♠"), Carte(12, "♥"), Carte(1, "♦")]))
print({Carte(1, "♦"), Carte(1, "♦")})   # hashable -> doublon retiré


# ---------------------------------------------------------------------------
# 2. LES ÉNUMÉRATIONS (Enum)
# ---------------------------------------------------------------------------
# Quand une valeur ne peut prendre qu'un nombre LIMITÉ de possibilités
# (jours, couleurs, statuts...), on utilise un Enum plutôt que des chaînes.
# Avantage : pas de faute de frappe possible ("termine" vs "terminé"), auto-complétion.
class Statut(Enum):
    EN_ATTENTE = "en attente"
    EN_COURS = "en cours"
    TERMINE = "terminé"

s = Statut.EN_COURS
print(s, s.name, s.value)           # Statut.EN_COURS EN_COURS en cours
print(s == Statut.EN_COURS)         # True
print(Statut("terminé"))            # retrouver un membre depuis sa valeur
for statut in Statut:               # on peut parcourir les membres
    print(" -", statut.value)

# auto() numérote automatiquement
class Direction(Enum):
    NORD = auto()
    EST = auto()
    SUD = auto()
    OUEST = auto()

    def tourner_droite(self):       # un Enum peut avoir des méthodes !
        membres = list(Direction)
        return membres[(membres.index(self) + 1) % 4]

print(Direction.NORD.tourner_droite(), Direction.OUEST.tourner_droite())

# Les Enum se marient très bien avec match/case :
def decrire(statut: Statut) -> str:
    match statut:
        case Statut.EN_ATTENTE:
            return "⏳ Pas encore commencé"
        case Statut.EN_COURS:
            return "🔄 En cours de traitement"
        case Statut.TERMINE:
            return "✅ Fini"

print(decrire(Statut.TERMINE))


# ---------------------------------------------------------------------------
# 3. LES CLASSES ABSTRAITES (ABC = Abstract Base Class)
# ---------------------------------------------------------------------------
# Une classe abstraite est un MODÈLE qu'on ne peut pas instancier directement.
# Elle déclare des méthodes que les sous-classes DOIVENT obligatoirement définir.
# C'est un "contrat" : toute sous-classe garantit avoir ces méthodes.
class MoyenPaiement(ABC):
    def __init__(self, titulaire):
        self.titulaire = titulaire

    @abstractmethod
    def payer(self, montant: float) -> bool:
        """Chaque moyen de paiement DOIT définir cette méthode."""

    def recu(self, montant):        # méthode concrète, héritée telle quelle
        return f"Reçu : {montant:.2f} € payés par {self.titulaire} ({type(self).__name__})"

class CarteBancaire(MoyenPaiement):
    def __init__(self, titulaire, plafond):
        super().__init__(titulaire)
        self.plafond = plafond

    def payer(self, montant):
        return montant <= self.plafond

class Paypal(MoyenPaiement):
    def payer(self, montant):
        return True

# MoyenPaiement("x")         # ❌ TypeError: Can't instantiate abstract class
# Une sous-classe qui oublie payer() ne peut pas non plus être instanciée -> l'erreur
# est détectée TOUT DE SUITE, pas au moment où on appelle la méthode manquante.
for moyen in [CarteBancaire("Alice", 500), Paypal("Bob")]:
    if moyen.payer(120):
        print(moyen.recu(120))


# ---------------------------------------------------------------------------
# 4. LES PROTOCOL : LE DUCK TYPING "OFFICIEL"
# ---------------------------------------------------------------------------
# Avec ABC, il faut HÉRITER de la classe. Avec Protocol, il suffit d'avoir les
# bonnes méthodes (duck typing), mais les outils (VS Code, mypy) peuvent le vérifier.
class Affichable(Protocol):
    def afficher(self) -> str: ...

class Facture:                      # n'hérite de rien !
    def afficher(self) -> str:
        return "🧾 Facture n°42"

class Graphique:
    def afficher(self) -> str:
        return "📊 Graphique des ventes"

def imprimer_tout(elements: list[Affichable]) -> None:
    for el in elements:
        print(el.afficher())

imprimer_tout([Facture(), Graphique()])


# ---------------------------------------------------------------------------
# 5. LA COMPOSITION EN PRATIQUE
# ---------------------------------------------------------------------------
# On construit des objets complexes en ASSEMBLANT des objets simples.
# Avantage : chaque pièce est indépendante, testable, remplaçable.
@dataclass
class Adresse:
    rue: str
    ville: str
    code_postal: str

@dataclass
class Moteur:
    puissance: int
    carburant: str = "essence"

@dataclass
class Voiture:
    marque: str
    moteur: Moteur                  # Voiture A UN Moteur
    options: list[str] = field(default_factory=list)

    def fiche(self):
        return f"{self.marque} {self.moteur.puissance} ch ({self.moteur.carburant}), options : {', '.join(self.options) or 'aucune'}"

v = Voiture("Renault", Moteur(110, "électrique"), ["GPS", "caméra de recul"])
print(v.fiche())
v.moteur = Moteur(150)              # on peut changer une pièce sans toucher au reste
print(v.fiche())

# L'injection de dépendance : on donne à l'objet ses "outils" de l'extérieur
class Boutique:
    def __init__(self, moyen_paiement: MoyenPaiement):
        self.moyen_paiement = moyen_paiement      # n'importe quel moyen de paiement

    def commander(self, montant):
        ok = self.moyen_paiement.payer(montant)
        return "Commande validée" if ok else "Paiement refusé"

print(Boutique(CarteBancaire("Alice", 100)).commander(250))
print(Boutique(Paypal("Bob")).commander(250))


# ---------------------------------------------------------------------------
# 6. __slots__ ET OBJETS IMMUABLES
# ---------------------------------------------------------------------------
# __slots__ fixe la liste des attributs autorisés : moins de mémoire (utile pour des
# millions d'objets) et protection contre les fautes de frappe.
class Pixel:
    __slots__ = ("x", "y", "couleur")
    def __init__(self, x, y, couleur):
        self.x, self.y, self.couleur = x, y, couleur

px = Pixel(1, 2, "rouge")
try:
    px.coulleur = "bleu"            # faute de frappe -> erreur au lieu d'un attribut fantôme
except AttributeError as e:
    print("Erreur détectée :", e)

# Avec les dataclasses : @dataclass(slots=True)  (Python 3.10+)
@dataclass(slots=True, frozen=True)
class Coordonnee:
    lat: float
    lon: float

print(Coordonnee(48.85, 2.35))


# ---------------------------------------------------------------------------
# 7. LES PRINCIPES SOLID (pour aller plus loin)
# ---------------------------------------------------------------------------
# Cinq principes pour un code orienté objet propre et facile à faire évoluer :
#   S - Single responsibility : une classe = une seule responsabilité
#   O - Open/closed           : ouverte à l'extension (nouvelles sous-classes),
#                               fermée à la modification (pas besoin de modifier l'existant)
#   L - Liskov substitution   : une sous-classe doit pouvoir remplacer son parent sans rien casser
#   I - Interface segregation : plusieurs petites interfaces valent mieux qu'une grosse
#   D - Dependency inversion  : dépendre d'abstractions (MoyenPaiement), pas de classes concrètes
#
# Exemple ci-dessus : Boutique dépend de MoyenPaiement (abstraction). On peut ajouter
# une classe Crypto(MoyenPaiement) sans modifier une seule ligne de Boutique (O et D).

print("Fin du chapitre 21 ✅")

# ---------------------------------------------------------------------------
# RÉSUMÉ
# ---------------------------------------------------------------------------
# - @dataclass : __init__, __repr__, __eq__ générés ; field(default_factory=list)
#   frozen=True (immuable), order=True (comparaisons), slots=True
# - Enum : ensemble fixe de valeurs nommées (Statut.TERMINE)
# - ABC + @abstractmethod : impose des méthodes aux sous-classes
# - Protocol : duck typing vérifiable par les outils
# - composition + injection de dépendance : des objets simples et assemblables
