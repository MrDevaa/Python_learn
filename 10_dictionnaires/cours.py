"""
CHAPITRE 10 — LES DICTIONNAIRES (dict)
======================================

Ce que tu vas apprendre :
  1. Créer un dictionnaire (paires clé -> valeur)
  2. Lire, ajouter, modifier, supprimer
  3. get() et les clés manquantes
  4. Parcourir : keys(), values(), items()
  5. Les dictionnaires imbriqués (données structurées)
  6. Compréhensions de dictionnaire
  7. Compter avec un dictionnaire (+ Counter, defaultdict)
"""

# ---------------------------------------------------------------------------
# 1. CRÉER UN DICTIONNAIRE
# ---------------------------------------------------------------------------
# Un dictionnaire associe des CLÉS à des VALEURS, comme un vrai dictionnaire
# associe un mot à sa définition. On l'écrit avec { clé: valeur, ... }.
personne = {
    "nom": "Dupont",
    "prenom": "Marie",
    "age": 34,
    "ville": "Lyon",
}
print(personne)

# Les clés doivent être IMMUABLES (str, int, tuple...) et UNIQUES.
# Les valeurs peuvent être n'importe quoi (même des listes ou d'autres dicts).
capitales = {"France": "Paris", "Japon": "Tokyo", "Brésil": "Brasília"}
positions = {(0, 0): "départ", (5, 3): "trésor"}   # tuple comme clé ✅

vide = {}                         # dict vide
autre = dict(nom="Alice", age=30) # autre façon de créer un dict


# ---------------------------------------------------------------------------
# 2. LIRE, AJOUTER, MODIFIER, SUPPRIMER
# ---------------------------------------------------------------------------
# Lire avec dict[clé]
print(personne["prenom"])         # Marie
# ⚠️ personne["email"] -> KeyError (la clé n'existe pas)

# Ajouter ou modifier : même syntaxe !
personne["email"] = "marie@exemple.com"   # n'existait pas -> AJOUT
personne["age"] = 35                      # existait -> MODIFICATION
print(personne)

# Supprimer
del personne["ville"]
email = personne.pop("email")             # supprime ET renvoie la valeur
print("Email retiré :", email)
print(personne)

# Fusionner deux dictionnaires (Python 3.9+)
infos_pro = {"metier": "ingénieure", "age": 36}
fusion = personne | infos_pro             # en cas de doublon, la droite gagne
print(fusion)
personne.update({"ville": "Paris"})       # modifie personne sur place

# Tester si une CLÉ existe
print("nom" in personne)                  # True
print("Marie" in personne)                # False : in teste les CLÉS, pas les valeurs
print(len(personne))                      # nombre de paires


# ---------------------------------------------------------------------------
# 3. get() : LIRE SANS RISQUE D'ERREUR
# ---------------------------------------------------------------------------
print(personne.get("telephone"))                  # None au lieu d'une KeyError
print(personne.get("telephone", "non renseigné")) # valeur par défaut

# setdefault : renvoie la valeur, et la crée si elle n'existe pas
personne.setdefault("loisirs", [])
personne["loisirs"].append("escalade")
print(personne["loisirs"])


# ---------------------------------------------------------------------------
# 4. PARCOURIR UN DICTIONNAIRE
# ---------------------------------------------------------------------------
stock = {"pommes": 12, "bananes": 0, "kiwis": 30}

for produit in stock:                     # par défaut on parcourt les CLÉS
    print(produit)

for quantite in stock.values():           # les VALEURS
    print(quantite)

for produit, quantite in stock.items():   # les PAIRES (le plus utile ⭐)
    etat = "rupture !" if quantite == 0 else f"{quantite} en stock"
    print(f"{produit:<8} : {etat}")

print(list(stock.keys()))                 # ['pommes', 'bananes', 'kiwis']
print("Total :", sum(stock.values()))

# Depuis Python 3.7, un dict garde l'ORDRE D'INSERTION des clés.

# Trier un dict par valeur :
for produit, qte in sorted(stock.items(), key=lambda paire: paire[1], reverse=True):
    print(produit, qte)


# ---------------------------------------------------------------------------
# 5. DICTIONNAIRES IMBRIQUÉS (structure de données réelle)
# ---------------------------------------------------------------------------
# C'est la forme des données JSON qu'on reçoit des sites web / API.
ecole = {
    "nom": "Lycée Victor Hugo",
    "eleves": [
        {"nom": "Alice", "notes": {"maths": 16, "français": 14}},
        {"nom": "Bob", "notes": {"maths": 11, "français": 15}},
    ],
}
print(ecole["eleves"][0]["notes"]["maths"])     # 16

for eleve in ecole["eleves"]:
    notes = eleve["notes"]
    moyenne = sum(notes.values()) / len(notes)
    print(f"{eleve['nom']} : moyenne {moyenne:.1f}")


# ---------------------------------------------------------------------------
# 6. COMPRÉHENSIONS DE DICTIONNAIRE
# ---------------------------------------------------------------------------
# {cle: valeur for element in sequence if condition}
carres = {n: n ** 2 for n in range(1, 6)}
print(carres)                       # {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}

prix_ht = {"livre": 10, "stylo": 2, "sac": 25}
prix_ttc = {article: round(p * 1.2, 2) for article, p in prix_ht.items()}
print(prix_ttc)

# Inverser un dictionnaire (valeurs -> clés)
inverse = {v: k for k, v in capitales.items()}
print(inverse["Tokyo"])             # Japon

# Créer un dict à partir de deux listes avec zip
noms = ["Alice", "Bob", "Chloé"]
ages = [30, 25, 28]
print(dict(zip(noms, ages)))


# ---------------------------------------------------------------------------
# 7. COMPTER AVEC UN DICTIONNAIRE
# ---------------------------------------------------------------------------
phrase = "le chat et le chien et le poisson"
compteur = {}
for mot in phrase.split():
    compteur[mot] = compteur.get(mot, 0) + 1     # 0 si le mot n'est pas encore là
print(compteur)

# La bibliothèque standard fait ça pour toi :
from collections import Counter, defaultdict

c = Counter(phrase.split())
print(c.most_common(2))             # [('le', 3), ('et', 2)]

# defaultdict crée automatiquement une valeur par défaut pour les clés manquantes
par_initiale = defaultdict(list)
for prenom in ["Alice", "Arthur", "Bob", "Béa", "Chloé"]:
    par_initiale[prenom[0]].append(prenom)
print(dict(par_initiale))           # {'A': ['Alice', 'Arthur'], 'B': [...], 'C': [...]}

print("Fin du chapitre 10 ✅")

# ---------------------------------------------------------------------------
# RÉSUMÉ
# ---------------------------------------------------------------------------
# - {cle: valeur}, d[cle] pour lire/écrire, del / pop pour supprimer
# - d.get(cle, defaut) évite les KeyError ; "cle in d" teste une clé
# - for k, v in d.items():  pour parcourir
# - {k: v for ...} compréhension ; dict(zip(cles, valeurs))
# - Counter et defaultdict (module collections) pour compter / regrouper
