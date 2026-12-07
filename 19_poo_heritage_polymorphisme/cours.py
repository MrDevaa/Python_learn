"""
CHAPITRE 19 — POO (3/5) : HÉRITAGE ET POLYMORPHISME
===================================================

Ce que tu vas apprendre :
  1. L'héritage : créer une classe à partir d'une autre
  2. Redéfinir (override) une méthode
  3. super() : appeler la méthode du parent
  4. isinstance() et issubclass()
  5. Le polymorphisme : même méthode, comportements différents
  6. Le "duck typing"
  7. L'héritage multiple et le MRO (aperçu)
  8. Héritage ou composition ?
"""

# ---------------------------------------------------------------------------
# 1. L'HÉRITAGE
# ---------------------------------------------------------------------------
# L'héritage permet de créer une classe ENFANT (sous-classe) qui récupère
# automatiquement tous les attributs et méthodes d'une classe PARENT (super-classe).
# Relation "EST UN" : un Chien EST UN Animal, une Voiture EST UN Véhicule.

class Animal:                                  # classe parent
    def __init__(self, nom, age):
        self.nom = nom
        self.age = age

    def manger(self):
        print(f"{self.nom} mange.")

    def dormir(self):
        print(f"{self.nom} dort. Zzz...")

    def parler(self):
        print(f"{self.nom} fait un bruit.")


class Chien(Animal):                           # Chien HÉRITE de Animal
    def rapporter(self):                       # méthode en PLUS, propre au chien
        print(f"{self.nom} rapporte la balle ! 🎾")


rex = Chien("Rex", 4)       # __init__ est hérité d'Animal
rex.manger()                # hérité
rex.dormir()                # hérité
rex.rapporter()             # propre à Chien

# Toutes les classes héritent en fait de "object", la classe de base de Python.


# ---------------------------------------------------------------------------
# 2. REDÉFINIR (OVERRIDE) UNE MÉTHODE
# ---------------------------------------------------------------------------
# Une classe enfant peut REMPLACER une méthode du parent en la redéfinissant.
class Chat(Animal):
    def parler(self):                          # remplace Animal.parler
        print(f"{self.nom} : Miaou !")

class Vache(Animal):
    def parler(self):
        print(f"{self.nom} : Meuuuh !")

Chat("Félix", 2).parler()
Vache("Marguerite", 6).parler()
rex.parler()                                   # Chien n'a pas redéfini parler -> version d'Animal


# ---------------------------------------------------------------------------
# 3. super() : RÉUTILISER LE CODE DU PARENT
# ---------------------------------------------------------------------------
# Très souvent, l'enfant veut AJOUTER des choses à la méthode du parent,
# pas tout réécrire. super() donne accès à la version du parent.
class Oiseau(Animal):
    def __init__(self, nom, age, envergure):
        super().__init__(nom, age)             # le parent s'occupe de nom et age
        self.envergure = envergure             # l'enfant ajoute son attribut

    def parler(self):
        super().parler()                       # d'abord le comportement du parent...
        print(f"...plus précisément : {self.nom} chante ! 🐦")   # ...puis l'ajout

    def voler(self):
        print(f"{self.nom} vole avec ses {self.envergure} cm d'envergure.")

titi = Oiseau("Titi", 1, 25)
titi.parler()
titi.voler()
print(vars(titi))

# ⚠️ Si l'enfant définit __init__ sans appeler super().__init__(...), les attributs
#    du parent (nom, age) ne seront JAMAIS créés -> AttributeError plus tard.


# ---------------------------------------------------------------------------
# 4. isinstance() ET issubclass()
# ---------------------------------------------------------------------------
print(isinstance(titi, Oiseau))       # True
print(isinstance(titi, Animal))       # True : un Oiseau EST UN Animal
print(isinstance(titi, Chien))        # False
print(issubclass(Chien, Animal))      # True
print(Oiseau.__mro__)                 # l'ordre de recherche des méthodes (voir partie 7)


# ---------------------------------------------------------------------------
# 5. LE POLYMORPHISME
# ---------------------------------------------------------------------------
# "Plusieurs formes" : on appelle la MÊME méthode sur des objets différents,
# et chacun réagit À SA MANIÈRE. Le code appelant n'a pas besoin de savoir
# quel est le type exact de chaque objet.
ferme = [Chat("Félix", 2), Vache("Marguerite", 6), Oiseau("Titi", 1, 25), Chien("Rex", 4)]

print("\n🌅 Le matin à la ferme :")
for animal in ferme:
    animal.parler()                   # pas de if/elif sur le type : chacun sait quoi faire !

# Exemple plus concret : des formes géométriques
import math

class Forme:
    def aire(self):
        raise NotImplementedError("Chaque forme doit définir sa propre aire")

    def decrire(self):
        # Cette méthode du PARENT appelle aire(), qui sera celle de l'ENFANT !
        return f"{type(self).__name__} d'aire {self.aire():.2f}"

class Rectangle(Forme):
    def __init__(self, largeur, hauteur):
        self.largeur, self.hauteur = largeur, hauteur
    def aire(self):
        return self.largeur * self.hauteur

class Carre(Rectangle):               # un carré EST UN rectangle particulier
    def __init__(self, cote):
        super().__init__(cote, cote)

class Cercle(Forme):
    def __init__(self, rayon):
        self.rayon = rayon
    def aire(self):
        return math.pi * self.rayon ** 2

formes = [Rectangle(3, 4), Carre(5), Cercle(1)]
for f in formes:
    print(f.decrire())
print("Aire totale :", round(sum(f.aire() for f in formes), 2))


# ---------------------------------------------------------------------------
# 6. LE DUCK TYPING 🦆
# ---------------------------------------------------------------------------
# "Si ça marche comme un canard et que ça cancane comme un canard, c'est un canard."
# En Python, pas besoin d'hériter d'une classe commune : il suffit d'avoir la bonne méthode.
class Robot:                          # n'hérite PAS d'Animal
    def __init__(self, nom):
        self.nom = nom
    def parler(self):
        print(f"{self.nom} : BIP BOUP 🤖")

for chose in [Chat("Grisou", 3), Robot("R2D2")]:
    chose.parler()                    # fonctionne : les deux ont une méthode parler()

# C'est pour ça que len() marche sur str, list, dict... : ils ont tous __len__ (chapitre 20).


# ---------------------------------------------------------------------------
# 7. HÉRITAGE MULTIPLE ET MRO (aperçu)
# ---------------------------------------------------------------------------
# Une classe peut hériter de PLUSIEURS parents. Souvent utilisé avec des "mixins" :
# de petites classes qui ajoutent UNE fonctionnalité.
class NageurMixin:
    def nager(self):
        print(f"{self.nom} nage. 🌊")

class VolantMixin:
    def voler(self):
        print(f"{self.nom} vole. ☁️")

class Canard(Animal, NageurMixin, VolantMixin):
    def parler(self):
        print(f"{self.nom} : Coin coin !")

donald = Canard("Donald", 3)
donald.parler()
donald.nager()
donald.voler()
# MRO (Method Resolution Order) : l'ordre dans lequel Python cherche une méthode
print([c.__name__ for c in Canard.__mro__])
# ⚠️ L'héritage multiple peut vite devenir compliqué : utilise-le avec modération.


# ---------------------------------------------------------------------------
# 8. HÉRITAGE OU COMPOSITION ?
# ---------------------------------------------------------------------------
# HÉRITAGE   -> relation "EST UN"   : un Chien EST UN Animal
# COMPOSITION -> relation "A UN"    : une Voiture A UN Moteur (un attribut qui est un objet)
class Moteur:
    def __init__(self, puissance):
        self.puissance = puissance
    def demarrer(self):
        return f"Vroum ! ({self.puissance} ch)"

class Voiture:
    def __init__(self, marque, puissance):
        self.marque = marque
        self.moteur = Moteur(puissance)        # composition : la voiture A UN moteur

    def demarrer(self):
        print(f"{self.marque} : {self.moteur.demarrer()}")

Voiture("Peugeot", 130).demarrer()
# 👉 Règle d'or : "préfère la composition à l'héritage" quand la relation "EST UN" n'est pas évidente.

print("Fin du chapitre 19 ✅")

# ---------------------------------------------------------------------------
# RÉSUMÉ
# ---------------------------------------------------------------------------
# - class Enfant(Parent):  -> hérite de tout
# - redéfinir une méthode = la réécrire dans l'enfant
# - super().methode(...) appelle la version du parent (surtout dans __init__)
# - polymorphisme : même appel, comportement adapté à chaque objet
# - duck typing : ce qui compte, ce sont les méthodes, pas le type
# - "EST UN" -> héritage ; "A UN" -> composition
