"""
CHAPITRE 20 — POO (4/5) : LES MÉTHODES SPÉCIALES ("dunder methods")
==================================================================

Ce que tu vas apprendre :
  1. Ce que sont les méthodes spéciales (__xxx__)
  2. Représentation : __str__ et __repr__
  3. Comparaison : __eq__, __lt__, ... (+ functools.total_ordering)
  4. Opérateurs arithmétiques : __add__, __mul__, ...
  5. Se comporter comme un conteneur : __len__, __getitem__, __contains__, __iter__
  6. __bool__, __call__, __hash__
  7. Les gestionnaires de contexte : __enter__ / __exit__ (le "with")
"""

from functools import total_ordering

# ---------------------------------------------------------------------------
# 1. QU'EST-CE QU'UNE MÉTHODE SPÉCIALE ?
# ---------------------------------------------------------------------------
# Ce sont des méthodes entourées de doubles underscores (Double UNDERscore = "dunder").
# Tu ne les appelles presque jamais directement : PYTHON les appelle pour toi
# quand tu utilises un opérateur ou une fonction intégrée.
#
#   len(x)      -> x.__len__()
#   x + y       -> x.__add__(y)
#   x == y      -> x.__eq__(y)
#   print(x)    -> x.__str__()
#   x[0]        -> x.__getitem__(0)
#   for e in x  -> x.__iter__()
#
# En les définissant dans TES classes, tes objets s'utilisent comme des types natifs !
print((5).__add__(3))       # 8 : c'est exactement ce que fait 5 + 3
print("abc".__len__())      # 3 : c'est ce que fait len("abc")


# ---------------------------------------------------------------------------
# 2. __str__ ET __repr__
# ---------------------------------------------------------------------------
# __str__  : affichage LISIBLE pour l'utilisateur          (print, str, f-string)
# __repr__ : affichage PRÉCIS pour le développeur          (console, listes, débogage)
#            idéalement, du code Python qui recrée l'objet
class Produit:
    def __init__(self, nom, prix):
        self.nom = nom
        self.prix = prix

    def __str__(self):
        return f"{self.nom} à {self.prix:.2f} €"

    def __repr__(self):
        return f"Produit({self.nom!r}, {self.prix!r})"     # !r = repr de la valeur (avec guillemets)

p = Produit("Café", 3.5)
print(p)                     # __str__  -> Café à 3.50 €
print(repr(p))               # __repr__ -> Produit('Café', 3.5)
print([p, Produit("Thé", 2)])  # les listes utilisent __repr__ pour leurs éléments
print(f"{p!r}")              # forcer repr dans une f-string
# 👉 Si tu n'en écris qu'un, écris __repr__ (Python l'utilise aussi à la place de __str__).


# ---------------------------------------------------------------------------
# 3. COMPARAISONS
# ---------------------------------------------------------------------------
# Par défaut, == compare l'IDENTITÉ (même objet en mémoire), pas le contenu :
print(Produit("Café", 3.5) == Produit("Café", 3.5))    # False !

# __eq__ (==), __ne__ (!=), __lt__ (<), __le__ (<=), __gt__ (>), __ge__ (>=)
# @total_ordering : définis __eq__ et __lt__, il génère automatiquement les autres.
@total_ordering
class Version:
    def __init__(self, texte):                 # ex : "3.12.1"
        self.numeros = tuple(int(n) for n in texte.split("."))

    def __eq__(self, autre):
        if not isinstance(autre, Version):
            return NotImplemented              # laisse Python gérer les types inconnus
        return self.numeros == autre.numeros

    def __lt__(self, autre):
        if not isinstance(autre, Version):
            return NotImplemented
        return self.numeros < autre.numeros    # les tuples se comparent élément par élément

    def __repr__(self):
        return f"Version('{'.'.join(map(str, self.numeros))}')"

v1, v2, v3 = Version("3.9.0"), Version("3.12.1"), Version("3.12.1")
print(v1 < v2, v2 == v3, v2 >= v1, v1 != v3)
print(sorted([Version("3.10"), Version("2.7"), Version("3.8")]))   # sorted utilise __lt__ !
print(max(v1, v2))


# ---------------------------------------------------------------------------
# 4. OPÉRATEURS ARITHMÉTIQUES
# ---------------------------------------------------------------------------
#  +  __add__     -  __sub__     *  __mul__     /  __truediv__
#  // __floordiv__  % __mod__    ** __pow__     -x __neg__     abs(x) __abs__
#  __radd__, __rmul__... : version "inversée" (quand l'objet est à DROITE : 3 * v)
#  __iadd__ : +=
class Vecteur:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __add__(self, autre):                  # v1 + v2
        return Vecteur(self.x + autre.x, self.y + autre.y)

    def __sub__(self, autre):                  # v1 - v2
        return Vecteur(self.x - autre.x, self.y - autre.y)

    def __mul__(self, scalaire):               # v * 3
        return Vecteur(self.x * scalaire, self.y * scalaire)

    def __rmul__(self, scalaire):              # 3 * v
        return self * scalaire

    def __neg__(self):                         # -v
        return Vecteur(-self.x, -self.y)

    def __abs__(self):                         # abs(v) = longueur du vecteur
        return (self.x ** 2 + self.y ** 2) ** 0.5

    def __eq__(self, autre):
        return isinstance(autre, Vecteur) and (self.x, self.y) == (autre.x, autre.y)

    def __repr__(self):
        return f"Vecteur({self.x}, {self.y})"

a = Vecteur(2, 3)
b = Vecteur(1, -1)
print(a + b, a - b, a * 2, 3 * a, -a, abs(Vecteur(3, 4)))
print(a + b == Vecteur(3, 2))
a += b                     # sans __iadd__, Python utilise __add__ et réaffecte
print(a)


# ---------------------------------------------------------------------------
# 5. SE COMPORTER COMME UN CONTENEUR
# ---------------------------------------------------------------------------
#  len(obj)       __len__          obj[i]        __getitem__
#  obj[i] = v     __setitem__      del obj[i]    __delitem__
#  x in obj       __contains__     for x in obj  __iter__
class Playlist:
    def __init__(self, nom):
        self.nom = nom
        self._titres = []

    def ajouter(self, titre):
        self._titres.append(titre)
        return self                            # renvoyer self permet d'enchaîner les appels

    def __len__(self):
        return len(self._titres)

    def __getitem__(self, index):              # permet p[0], p[-1], p[1:3] ET la boucle for
        return self._titres[index]

    def __contains__(self, titre):
        return titre in self._titres

    def __iter__(self):
        return iter(self._titres)

    def __repr__(self):
        return f"Playlist({self.nom!r}, {len(self)} titres)"

playlist = Playlist("Road trip").ajouter("Bohemian Rhapsody").ajouter("Hotel California").ajouter("Africa")
print(playlist, len(playlist))
print(playlist[0], "|", playlist[-1], "|", playlist[0:2])
print("Africa" in playlist)
for numero, titre in enumerate(playlist, start=1):
    print(f"  {numero}. {titre}")
print(sorted(playlist))                       # fonctionne car l'objet est itérable


# ---------------------------------------------------------------------------
# 6. __bool__, __call__, __hash__
# ---------------------------------------------------------------------------
class Panier:
    def __init__(self):
        self.articles = []

    def __bool__(self):                        # utilisé par if panier:
        return len(self.articles) > 0

panier = Panier()
print("Panier non vide ?", bool(panier))
if not panier:
    print("Le panier est vide")
# (sans __bool__, Python utiliserait __len__ s'il existe, sinon l'objet est toujours "vrai")

class Multiplicateur:
    def __init__(self, facteur):
        self.facteur = facteur

    def __call__(self, x):                     # rend l'objet "appelable" comme une fonction
        return x * self.facteur

triple = Multiplicateur(3)
print(triple(14))                              # 42 : on appelle l'objet comme une fonction !

# __hash__ : nécessaire pour utiliser un objet comme clé de dict ou dans un set.
# ⚠️ Si tu définis __eq__ sans __hash__, l'objet devient NON hashable.
class Couleur:
    def __init__(self, r, g, b):
        self.rgb = (r, g, b)
    def __eq__(self, autre):
        return isinstance(autre, Couleur) and self.rgb == autre.rgb
    def __hash__(self):
        return hash(self.rgb)                  # basé sur les MÊMES données que __eq__
    def __repr__(self):
        return f"Couleur{self.rgb}"

print({Couleur(255, 0, 0), Couleur(255, 0, 0), Couleur(0, 0, 255)})   # doublon retiré


# ---------------------------------------------------------------------------
# 7. GESTIONNAIRE DE CONTEXTE : __enter__ et __exit__
# ---------------------------------------------------------------------------
# C'est ce qui fait fonctionner "with open(...) as f:".
# __enter__ est appelé au début du bloc, __exit__ à la fin (même en cas d'erreur).
import time

class Chronometre:
    def __init__(self, nom):
        self.nom = nom

    def __enter__(self):
        self.debut = time.perf_counter()
        return self                            # valeur récupérée par "as"

    def __exit__(self, type_exc, valeur_exc, traceback):
        duree = time.perf_counter() - self.debut
        print(f"⏱️  {self.nom} : {duree * 1000:.1f} ms")
        return False                           # False = ne pas étouffer une éventuelle exception

with Chronometre("Somme d'un million de nombres"):
    sum(range(1_000_000))

print("Fin du chapitre 20 ✅")

# ---------------------------------------------------------------------------
# RÉSUMÉ DES MÉTHODES SPÉCIALES LES PLUS UTILES
# ---------------------------------------------------------------------------
# __init__       constructeur              __repr__ / __str__   affichage
# __eq__ __lt__  comparaisons              __hash__             clé de dict / set
# __add__ __mul__ ... opérateurs           __len__ __getitem__  conteneur
# __iter__       boucle for                __contains__         in
# __bool__       if obj:                   __call__             obj()
# __enter__ / __exit__   with
