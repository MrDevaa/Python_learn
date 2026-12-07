"""
CHAPITRE 13 — MODULES, PACKAGES ET BIBLIOTHÈQUE STANDARD
========================================================

Ce que tu vas apprendre :
  1. Importer un module (import, from ... import, as)
  2. Créer son propre module
  3. if __name__ == "__main__"
  4. Les packages (dossiers de modules)
  5. Tour de la bibliothèque standard : math, random, datetime, time,
     os, pathlib, sys, collections, itertools, statistics, string
  6. Installer des bibliothèques externes avec pip (et les environnements virtuels)
"""

# ---------------------------------------------------------------------------
# 1. IMPORTER UN MODULE
# ---------------------------------------------------------------------------
# Un MODULE = un fichier .py qui contient des fonctions, des variables, des classes.
# Python est livré avec des centaines de modules : la "bibliothèque standard".

import math                        # importe tout le module
print(math.sqrt(16))               # on préfixe par le nom du module : math.xxx
print(math.pi)

from math import floor, ceil       # importe seulement certains noms
print(floor(3.7), ceil(3.2))       # plus besoin du préfixe

import statistics as stats         # alias (surnom) pour raccourcir
print(stats.mean([10, 12, 14]))

from math import factorial as fact # alias sur un nom importé
print(fact(5))

# ❌ from math import *   -> importe TOUT sans préfixe : à éviter (on ne sait plus d'où viennent les noms)

# Convention : les imports se placent en HAUT du fichier, dans cet ordre :
#   1) bibliothèque standard   2) bibliothèques externes   3) tes propres modules
# (ici on les met au fil du cours pour l'explication)

# Voir le contenu d'un module :
print([nom for nom in dir(math) if not nom.startswith("_")][:10], "...")


# ---------------------------------------------------------------------------
# 2. CRÉER SON PROPRE MODULE
# ---------------------------------------------------------------------------
# Regarde le fichier outils_geometrie.py dans ce dossier : c'est un module "maison".
# Comme il est dans le même dossier que ce fichier, on peut l'importer directement :
import outils_geometrie

print(outils_geometrie.aire_cercle(2))
print(outils_geometrie.distance((0, 0), (3, 4)))

from outils_geometrie import aire_rectangle
print(aire_rectangle(3, 5))


# ---------------------------------------------------------------------------
# 3. if __name__ == "__main__"
# ---------------------------------------------------------------------------
# Chaque module a une variable spéciale __name__ :
#   - "__main__"            si le fichier est LANCÉ directement
#   - le nom du module      s'il est IMPORTÉ
print("Ici __name__ vaut :", __name__)
print("Dans le module importé, __name__ vaut :", outils_geometrie.__name__)
# C'est pour ça que le bloc de test de outils_geometrie.py ne s'est pas exécuté !


# ---------------------------------------------------------------------------
# 4. LES PACKAGES
# ---------------------------------------------------------------------------
# Un PACKAGE = un DOSSIER qui contient des modules (+ souvent un fichier __init__.py).
#
#   mon_jeu/
#   ├── main.py
#   └── moteur/              <- package
#       ├── __init__.py
#       ├── graphismes.py
#       └── sons.py
#
# Dans main.py :
#   from moteur import graphismes
#   from moteur.sons import jouer_son
#
# Tu verras un vrai package dans le projet final (chapitre 22).


# ---------------------------------------------------------------------------
# 5. TOUR DE LA BIBLIOTHÈQUE STANDARD
# ---------------------------------------------------------------------------

# --- random : le hasard ---------------------------------------------------
import random
random.seed(42)                         # (facultatif) rend le hasard reproductible
print(random.randint(1, 6))             # entier entre 1 et 6 INCLUS
print(random.random())                  # float entre 0 et 1
print(random.uniform(1.5, 3.5))         # float dans un intervalle
print(random.choice(["pile", "face"]))  # un élément au hasard
print(random.sample(range(1, 50), 6))   # 6 éléments distincts
cartes = ["As", "Roi", "Dame", "Valet"]
random.shuffle(cartes)                  # mélange sur place
print(cartes)
print(random.choices(["A", "B"], weights=[90, 10], k=5))   # tirage pondéré

# --- math ---------------------------------------------------------------
print(math.sqrt(2), math.pow(2, 8), math.floor(-2.5), math.ceil(-2.5))
print(math.gcd(12, 18), math.lcm(4, 6))     # PGCD et PPCM
print(math.cos(math.pi), math.log10(1000))
print(math.isclose(0.1 + 0.2, 0.3))         # comparer des floats proprement -> True

# --- datetime : dates et heures ------------------------------------------
from datetime import date, datetime, timedelta

aujourd_hui = date.today()
maintenant = datetime.now()
print("Aujourd'hui :", aujourd_hui)
print("Maintenant  :", maintenant.strftime("%d/%m/%Y %H:%M:%S"))   # formater
noel = date(aujourd_hui.year, 12, 25)
if noel < aujourd_hui:
    noel = date(aujourd_hui.year + 1, 12, 25)
print("Jours avant Noël :", (noel - aujourd_hui).days)
print("Dans 100 jours   :", aujourd_hui + timedelta(days=100))
print("Lu depuis un texte :", datetime.strptime("14/07/2026", "%d/%m/%Y").date())
print("Jour de la semaine (0 = lundi) :", aujourd_hui.weekday())

# --- time : mesurer le temps, faire des pauses -----------------------------
import time
debut = time.perf_counter()
sum(range(1_000_000))
print(f"Calcul effectué en {time.perf_counter() - debut:.4f} s")
# time.sleep(1)   # met le programme en pause 1 seconde

# --- pathlib et os : fichiers et dossiers -----------------------------------
from pathlib import Path
import os

ici = Path(__file__).parent              # dossier contenant ce fichier
print("Dossier actuel :", ici.name)
for fichier in sorted(ici.glob("*.py")):
    print("  -", fichier.name, f"({fichier.stat().st_size} octets)")
print("Chemin construit :", ici / "donnees" / "fichier.txt")   # / pour assembler des chemins
print("Variable d'environnement OS :", os.name)

# --- sys : infos sur Python -----------------------------------------------
import sys
print("Version de Python :", sys.version.split()[0])
# sys.argv : les arguments passés en ligne de commande (python cours.py arg1 arg2)
# sys.exit() : quitter le programme

# --- collections : structures de données en plus ---------------------------
from collections import Counter, defaultdict, deque, namedtuple

print(Counter("abracadabra").most_common(3))
file = deque([1, 2, 3])
file.appendleft(0)                       # ajout rapide des deux côtés
file.pop()
print(file)
Point = namedtuple("Point", ["x", "y"])  # tuple avec des noms de champs
p = Point(3, 4)
print(p.x, p.y, p)

# --- itertools : outils pour les boucles -----------------------------------
import itertools
print(list(itertools.permutations("ABC", 2)))           # arrangements
print(list(itertools.combinations([1, 2, 3, 4], 2)))    # combinaisons
print(list(itertools.product("ab", [1, 2])))            # produit cartésien
print(list(itertools.chain([1, 2], [3], [4, 5])))       # enchaîner des listes

# --- statistics -------------------------------------------------------------
notes = [12, 15, 9, 18, 15, 11]
print("moyenne", stats.mean(notes), "| médiane", stats.median(notes),
      "| mode", stats.mode(notes), "| écart-type", round(stats.stdev(notes), 2))

# --- string : constantes utiles ---------------------------------------------
import string
print(string.ascii_lowercase)
print(string.digits)
print(string.punctuation)


# ---------------------------------------------------------------------------
# 6. LES BIBLIOTHÈQUES EXTERNES (pip)
# ---------------------------------------------------------------------------
# Des centaines de milliers de bibliothèques sont disponibles sur https://pypi.org
# On les installe avec pip, dans le terminal (pas dans un fichier Python) :
#
#   1) Créer un environnement virtuel (un Python isolé pour CE projet) :
#        python -m venv .venv
#   2) L'activer :
#        Windows :      .venv\Scripts\activate
#        Mac/Linux :    source .venv/bin/activate
#   3) Installer une bibliothèque :
#        pip install requests
#   4) Sauvegarder la liste des dépendances :
#        pip freeze > requirements.txt
#   5) Les réinstaller ailleurs :
#        pip install -r requirements.txt
#
# Bibliothèques célèbres : requests (web), pandas (données), numpy (calcul),
# matplotlib (graphiques), flask/django/fastapi (sites web), pygame (jeux), pytest (tests).
#
# Ce cours n'utilise QUE la bibliothèque standard : rien à installer !

print("Fin du chapitre 13 ✅")

# ---------------------------------------------------------------------------
# RÉSUMÉ
# ---------------------------------------------------------------------------
# - import module / from module import nom / import module as alias
# - tout fichier .py est un module ; un dossier de modules est un package
# - if __name__ == "__main__": -> code exécuté seulement si on lance le fichier
# - stdlib : random, math, datetime, time, pathlib, os, sys, collections, itertools...
# - pip install + venv pour les bibliothèques externes
