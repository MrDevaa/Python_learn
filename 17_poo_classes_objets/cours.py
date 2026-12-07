"""
CHAPITRE 17 — POO (1/5) : CLASSES ET OBJETS
===========================================

Ce que tu vas apprendre :
  1. Pourquoi la programmation orientée objet (POO) ?
  2. Définir une classe et créer des objets (instances)
  3. Le constructeur __init__ et self
  4. Les attributs d'instance
  5. Les méthodes
  6. Les objets qui interagissent entre eux
  7. __str__ pour un affichage lisible (aperçu)
"""

# ---------------------------------------------------------------------------
# 1. POURQUOI LA POO ?
# ---------------------------------------------------------------------------
# Jusqu'ici on avait des DONNÉES (variables, dicts) d'un côté et des FONCTIONS de l'autre :
#
#   chien = {"nom": "Rex", "age": 3}
#   def aboyer(chien): print(f"{chien['nom']} : Wouf !")
#
# La POO regroupe les données ET les comportements dans un même "objet".
#   - Une CLASSE est un PLAN, un MOULE (ex : le plan d'une maison)
#   - Un OBJET (ou INSTANCE) est une chose concrète construite avec ce plan
#     (ex : ta maison, celle du voisin... chacune avec sa couleur, son adresse)
#
#   Classe Chien  ->  objets : rex, medor, milou
#   - ATTRIBUTS (ce que l'objet A)    : nom, age, race
#   - MÉTHODES  (ce que l'objet FAIT) : aboyer(), manger(), dormir()
#
# Tu utilises des objets depuis le début ! "bonjour".upper() :
# "bonjour" est un objet de la classe str, et upper() est une de ses méthodes.
print(type("bonjour"), type([1, 2]), type(42))


# ---------------------------------------------------------------------------
# 2. LA CLASSE LA PLUS SIMPLE
# ---------------------------------------------------------------------------
# Convention : les noms de classes en PascalCase (MajusculeAuDébutDeChaqueMot).
class Vide:
    pass                     # pass = "rien" (une classe vide)

objet1 = Vide()              # on crée un objet en "appelant" la classe
objet2 = Vide()
print(objet1)                # <__main__.Vide object at 0x...>
print(objet1 is objet2)      # False : ce sont deux objets différents


# ---------------------------------------------------------------------------
# 3. LE CONSTRUCTEUR __init__ ET self
# ---------------------------------------------------------------------------
# __init__ est une méthode spéciale appelée AUTOMATIQUEMENT à la création de l'objet.
# Elle sert à donner leurs valeurs de départ aux attributs.
#
# self représente L'OBJET LUI-MÊME (celui qu'on est en train de créer / d'utiliser).
# C'est toujours le PREMIER paramètre des méthodes. Python le remplit tout seul.
class Chien:
    def __init__(self, nom, race, age=1):
        self.nom = nom           # on attache la valeur "nom" à CET objet
        self.race = race
        self.age = age
        self.energie = 100       # attribut avec une valeur de départ fixe

rex = Chien("Rex", "berger allemand", 3)    # Python appelle Chien.__init__(rex, "Rex", ...)
milou = Chien("Milou", "fox-terrier")

print(rex.nom, rex.race, rex.age)           # accès aux attributs avec le point
print(milou.nom, milou.age)                 # chaque objet a SES propres valeurs


# ---------------------------------------------------------------------------
# 4. LES ATTRIBUTS D'INSTANCE
# ---------------------------------------------------------------------------
# On peut lire et modifier les attributs :
milou.age = 2
print(f"{milou.nom} a maintenant {milou.age} ans")

# Voir tous les attributs d'un objet :
print(vars(rex))     # {'nom': 'Rex', 'race': 'berger allemand', 'age': 3, 'energie': 100}

# Fonctions utiles :
print(hasattr(rex, "nom"), getattr(rex, "race"), isinstance(rex, Chien))


# ---------------------------------------------------------------------------
# 5. LES MÉTHODES
# ---------------------------------------------------------------------------
# Une méthode est une fonction définie DANS la classe. Elle reçoit self et peut donc
# lire/modifier les attributs de l'objet.
class Chat:
    def __init__(self, nom, couleur):
        self.nom = nom
        self.couleur = couleur
        self.faim = 5            # 0 = repu, 10 = affamé
        self.vies = 9

    def miauler(self):
        print(f"{self.nom} : Miaou !")

    def manger(self, quantite=3):
        self.faim = max(0, self.faim - quantite)     # on modifie l'état de l'objet
        print(f"{self.nom} mange. Faim : {self.faim}/10")

    def jouer(self):
        self.faim = min(10, self.faim + 2)
        print(f"{self.nom} joue avec une pelote. Faim : {self.faim}/10")

    def est_affame(self):        # une méthode peut renvoyer une valeur
        return self.faim >= 7

    def se_presenter(self):
        self.miauler()           # une méthode peut appeler une autre méthode via self
        print(f"Je suis {self.nom}, un chat {self.couleur}.")


tom = Chat("Tom", "gris")
tom.se_presenter()
tom.jouer()
tom.jouer()
print("Affamé ?", tom.est_affame())
tom.manger(5)
print("Affamé ?", tom.est_affame())

# En coulisses, tom.manger(5) est équivalent à Chat.manger(tom, 5)
# -> c'est pour ça que self reçoit tom !


# ---------------------------------------------------------------------------
# 6. DES OBJETS QUI INTERAGISSENT
# ---------------------------------------------------------------------------
# Un attribut peut contenir un autre objet, une liste d'objets, etc.
class Livre:
    def __init__(self, titre, auteur, pages):
        self.titre = titre
        self.auteur = auteur
        self.pages = pages

class Etagere:
    def __init__(self, capacite):
        self.capacite = capacite
        self.livres = []                      # une liste d'objets Livre

    def ajouter(self, livre):
        if len(self.livres) >= self.capacite:
            print(f"❌ Plus de place pour « {livre.titre} »")
            return False
        self.livres.append(livre)
        print(f"📗 « {livre.titre} » rangé")
        return True

    def total_pages(self):
        return sum(livre.pages for livre in self.livres)

    def lister(self):
        for livre in self.livres:
            print(f"   - {livre.titre} ({livre.auteur}, {livre.pages} p.)")

etagere = Etagere(capacite=2)
etagere.ajouter(Livre("Le Petit Prince", "Saint-Exupéry", 96))
etagere.ajouter(Livre("1984", "Orwell", 328))
etagere.ajouter(Livre("Dune", "Herbert", 896))
etagere.lister()
print("Pages au total :", etagere.total_pages())


# ---------------------------------------------------------------------------
# 7. AFFICHER UN OBJET JOLIMENT : __str__ (détaillé au chapitre 20)
# ---------------------------------------------------------------------------
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):                       # utilisé par print() et str()
        return f"Point({self.x}, {self.y})"

    def distance_origine(self):
        return (self.x ** 2 + self.y ** 2) ** 0.5

p = Point(3, 4)
print(p)                                     # Point(3, 4) au lieu de <__main__.Point object...>
print(f"Distance à l'origine : {p.distance_origine()}")


# ---------------------------------------------------------------------------
# VOCABULAIRE À RETENIR
# ---------------------------------------------------------------------------
# classe      : le plan / le moule                         class Chat:
# objet       : une instance concrète de la classe         tom = Chat("Tom", "gris")
# attribut    : une donnée de l'objet                      tom.nom
# méthode     : une fonction de l'objet                    tom.manger()
# constructeur: __init__, appelé à la création
# self        : l'objet sur lequel on travaille

print("Fin du chapitre 17 ✅")
