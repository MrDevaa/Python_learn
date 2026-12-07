"""
CHAPITRE 18 — POO (2/5) : ENCAPSULATION, PROPRIÉTÉS, ATTRIBUTS ET MÉTHODES DE CLASSE
===================================================================================

Ce que tu vas apprendre :
  1. L'encapsulation : protéger l'état interne d'un objet
  2. Les conventions _protege et __prive
  3. Les propriétés (@property) : getters et setters "à la Python"
  4. Les attributs de CLASSE (partagés) vs d'INSTANCE
  5. Les méthodes de classe (@classmethod) : constructeurs alternatifs
  6. Les méthodes statiques (@staticmethod)
"""

# ---------------------------------------------------------------------------
# 1. LE PROBLÈME : N'IMPORTE QUI PEUT TOUT MODIFIER
# ---------------------------------------------------------------------------
class CompteNaif:
    def __init__(self, solde):
        self.solde = solde

c = CompteNaif(100)
c.solde = -1_000_000        # 😱 rien n'empêche de mettre un solde absurde
print("Solde naïf :", c.solde)

# L'ENCAPSULATION consiste à cacher les détails internes d'un objet et à n'exposer
# que des méthodes contrôlées. L'objet garantit lui-même que son état reste valide.


# ---------------------------------------------------------------------------
# 2. LES CONVENTIONS DE NOMMAGE
# ---------------------------------------------------------------------------
# Python n'a pas de vrai "private" comme Java. Il utilise des CONVENTIONS :
#   nom       -> public : utilisable par tout le monde
#   _nom      -> "protégé" : "usage interne, n'y touche pas depuis l'extérieur"
#   __nom     -> "privé" : Python le renomme en _Classe__nom (name mangling)
#                pour éviter les accès et les conflits accidentels
class Coffre:
    def __init__(self, code):
        self.proprietaire = "Alice"   # public
        self._tentatives = 0          # protégé (convention)
        self.__code = code            # privé (renommé)

    def ouvrir(self, code):
        self._tentatives += 1
        return code == self.__code    # à l'intérieur de la classe, aucun problème

coffre = Coffre("1234")
print(coffre.ouvrir("0000"), coffre.ouvrir("1234"))
print(coffre._tentatives)             # possible, mais on ne devrait pas
# print(coffre.__code)                # ❌ AttributeError
print(coffre._Coffre__code)           # possible en trichant... "nous sommes entre adultes consentants"


# ---------------------------------------------------------------------------
# 3. LES PROPRIÉTÉS : @property
# ---------------------------------------------------------------------------
# Une propriété ressemble à un attribut de l'extérieur (obj.x), mais exécute
# une méthode en coulisses. Ça permet de VALIDER ou de CALCULER une valeur.
class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius        # ⚠️ ceci passe déjà par le setter ci-dessous !

    @property
    def celsius(self):                # GETTER : appelé quand on LIT t.celsius
        return self._celsius

    @celsius.setter
    def celsius(self, valeur):        # SETTER : appelé quand on ÉCRIT t.celsius = ...
        if valeur < -273.15:
            raise ValueError("Impossible : en dessous du zéro absolu !")
        self._celsius = valeur

    @property
    def fahrenheit(self):             # propriété CALCULÉE, en lecture seule (pas de setter)
        return self._celsius * 9 / 5 + 32

    @property
    def kelvin(self):
        return self._celsius + 273.15

t = Temperature(25)
print(t.celsius, t.fahrenheit, t.kelvin)   # pas de parenthèses : on dirait des attributs
t.celsius = 100                            # passe par le setter (validation)
print(t.fahrenheit)

try:
    t.celsius = -300
except ValueError as e:
    print("Refusé :", e)

try:
    t.fahrenheit = 50                      # pas de setter -> lecture seule
except AttributeError as e:
    print("Refusé :", e)

# Exemple : un solde protégé
class Compte:
    def __init__(self, titulaire):
        self.titulaire = titulaire
        self._solde = 0

    @property
    def solde(self):                  # lecture autorisée...
        return self._solde
    # ...mais pas de setter : on ne peut modifier le solde QUE via deposer/retirer

    def deposer(self, montant):
        if montant <= 0:
            raise ValueError("Montant invalide")
        self._solde += montant

compte = Compte("Bob")
compte.deposer(50)
print("Solde de Bob :", compte.solde)
# compte.solde = 1_000_000            # ❌ AttributeError : property has no setter

# 👉 En Python, on commence avec des attributs publics simples. On les transforme
#    en propriétés PLUS TARD si besoin : le code qui les utilise ne change pas !


# ---------------------------------------------------------------------------
# 4. ATTRIBUTS DE CLASSE vs ATTRIBUTS D'INSTANCE
# ---------------------------------------------------------------------------
# Un attribut de CLASSE est défini directement dans la classe (hors des méthodes).
# Il est PARTAGÉ par toutes les instances.
class Joueur:
    nb_joueurs = 0                    # attribut de classe : compteur commun
    SCORE_MAX = 1000                  # constante de classe

    def __init__(self, pseudo):
        self.pseudo = pseudo          # attribut d'instance : propre à chaque joueur
        self.score = 0
        Joueur.nb_joueurs += 1        # on modifie l'attribut de CLASSE via le nom de la classe

    def gagner(self, points):
        self.score = min(self.score + points, self.SCORE_MAX)   # lu via self, ça marche aussi

j1 = Joueur("Neo")
j2 = Joueur("Trinity")
print("Nombre de joueurs :", Joueur.nb_joueurs)    # 2
j1.gagner(1500)
print(j1.pseudo, j1.score, "| score max :", Joueur.SCORE_MAX)

# ⚠️ Piège : self.nb_joueurs += 1 créerait un attribut d'INSTANCE qui cache celui de la classe.
# ⚠️ Piège : un attribut de classe MUTABLE (liste) est partagé par tous les objets !
class MauvaisSac:
    contenu = []                      # partagé par TOUS les sacs 😱
    def ajouter(self, x):
        self.contenu.append(x)

s1, s2 = MauvaisSac(), MauvaisSac()
s1.ajouter("pomme")
print("Contenu de s2 :", s2.contenu)  # ['pomme'] -> mets les listes dans __init__ !


# ---------------------------------------------------------------------------
# 5. MÉTHODES DE CLASSE : @classmethod
# ---------------------------------------------------------------------------
# Elles reçoivent la CLASSE (cls) au lieu de l'instance (self).
# Usage n°1 : les CONSTRUCTEURS ALTERNATIFS (créer un objet d'une autre façon).
from datetime import date

class Personne:
    def __init__(self, nom, annee_naissance):
        self.nom = nom
        self.annee_naissance = annee_naissance

    @classmethod
    def depuis_age(cls, nom, age):            # "cls" = la classe Personne
        return cls(nom, date.today().year - age)

    @classmethod
    def depuis_texte(cls, texte):             # ex : "Alice;1995"
        nom, annee = texte.split(";")
        return cls(nom, int(annee))

    @property
    def age(self):
        return date.today().year - self.annee_naissance

p1 = Personne("Alice", 1995)
p2 = Personne.depuis_age("Bob", 30)
p3 = Personne.depuis_texte("Chloé;2001")
for p in (p1, p2, p3):
    print(f"{p.nom} est né(e) en {p.annee_naissance} ({p.age} ans)")

# Exemple dans la bibliothèque standard : date.today(), datetime.fromisoformat(), dict.fromkeys()


# ---------------------------------------------------------------------------
# 6. MÉTHODES STATIQUES : @staticmethod
# ---------------------------------------------------------------------------
# Ni self, ni cls : c'est une fonction normale, rangée dans la classe parce
# qu'elle a un lien logique avec elle.
class Validateur:
    @staticmethod
    def email_valide(email):
        return "@" in email and "." in email.split("@")[-1]

    @staticmethod
    def code_postal_valide(cp):
        return len(cp) == 5 and cp.isdigit()

print(Validateur.email_valide("alice@mail.fr"), Validateur.email_valide("pas-un-email"))
print(Validateur.code_postal_valide("75001"))


# ---------------------------------------------------------------------------
# RÉCAPITULATIF : QUEL TYPE DE MÉTHODE ?
# ---------------------------------------------------------------------------
#  méthode d'instance  def f(self, ...)    -> travaille sur UN objet (le cas le plus courant)
#  @classmethod        def f(cls, ...)     -> travaille sur la classe (constructeurs alternatifs)
#  @staticmethod       def f(...)          -> fonction utilitaire rangée dans la classe
#  @property           def f(self)         -> s'utilise comme un attribut (obj.f)

print("Fin du chapitre 18 ✅")
