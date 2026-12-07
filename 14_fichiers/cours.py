"""
CHAPITRE 14 — LIRE ET ÉCRIRE DES FICHIERS (texte, CSV, JSON)
============================================================

Ce que tu vas apprendre :
  1. Ouvrir un fichier avec open() et le bloc with
  2. Les modes : lecture "r", écriture "w", ajout "a"
  3. Lire un fichier : read(), readlines(), boucle for
  4. Les chemins avec pathlib
  5. Les fichiers CSV (tableaux) avec le module csv
  6. Les fichiers JSON (données structurées) avec le module json

Ce fichier crée un dossier "donnees/" à côté de lui pour ses essais.
"""

import csv
import json
from pathlib import Path

# On travaille dans un sous-dossier à côté de ce fichier, quel que soit l'endroit d'où on le lance.
DOSSIER = Path(__file__).parent / "donnees"
DOSSIER.mkdir(exist_ok=True)          # crée le dossier s'il n'existe pas


# ---------------------------------------------------------------------------
# 1. ÉCRIRE UN FICHIER TEXTE
# ---------------------------------------------------------------------------
# open(chemin, mode, encoding) ouvre un fichier.
# Le bloc "with" FERME AUTOMATIQUEMENT le fichier à la fin, même en cas d'erreur. ✅
#
# Modes principaux :
#   "r"  lecture (par défaut)       -> erreur si le fichier n'existe pas
#   "w"  écriture                   -> crée le fichier, ou l'ÉCRASE s'il existe ⚠️
#   "a"  ajout (append)             -> écrit à la fin sans effacer
#   "x"  création exclusive         -> erreur si le fichier existe déjà
# + "b" pour les fichiers binaires (images...) : "rb", "wb"
#
# Toujours préciser encoding="utf-8" pour gérer les accents correctement.

chemin_texte = DOSSIER / "journal.txt"

with open(chemin_texte, "w", encoding="utf-8") as f:
    f.write("Cher journal,\n")             # write n'ajoute PAS de retour à la ligne
    f.write("Aujourd'hui j'ai appris les fichiers en Python.\n")
    lignes = ["C'était facile.\n", "Demain : le JSON !\n"]
    f.writelines(lignes)                    # écrit une liste de chaînes

# Ajouter à la fin
with open(chemin_texte, "a", encoding="utf-8") as f:
    f.write("P.S. : n'oublie pas encoding='utf-8' 😉\n")
    print("Ligne écrite avec print()", file=f)   # print peut écrire dans un fichier !

print(f"Fichier créé : {chemin_texte.name}")


# ---------------------------------------------------------------------------
# 2. LIRE UN FICHIER TEXTE
# ---------------------------------------------------------------------------
# a) Tout d'un coup -> une seule chaîne
with open(chemin_texte, encoding="utf-8") as f:     # "r" est le mode par défaut
    contenu = f.read()
print("--- read() ---")
print(contenu)

# b) Ligne par ligne avec une boucle (le mieux pour les gros fichiers : peu de mémoire)
print("--- boucle for ---")
with open(chemin_texte, encoding="utf-8") as f:
    for numero, ligne in enumerate(f, start=1):
        print(f"{numero:>2} | {ligne.rstrip()}")     # rstrip() enlève le \n final

# c) Toutes les lignes dans une liste
with open(chemin_texte, encoding="utf-8") as f:
    toutes = f.readlines()                           # garde les \n
print("Nombre de lignes :", len(toutes))

# Astuce : enlever les \n directement
with open(chemin_texte, encoding="utf-8") as f:
    propres = f.read().splitlines()
print(propres[0])


# ---------------------------------------------------------------------------
# 3. pathlib : LA MANIÈRE MODERNE DE GÉRER LES CHEMINS
# ---------------------------------------------------------------------------
print("Existe ?", chemin_texte.exists())
print("Nom :", chemin_texte.name, "| Extension :", chemin_texte.suffix, "| Sans ext. :", chemin_texte.stem)
print("Taille :", chemin_texte.stat().st_size, "octets")

# Raccourcis pour les petits fichiers (ouvrent et ferment tout seuls) :
(DOSSIER / "rapide.txt").write_text("Écrit en une ligne !", encoding="utf-8")
print((DOSSIER / "rapide.txt").read_text(encoding="utf-8"))

# Lister les fichiers d'un dossier
print("Fichiers :", [p.name for p in DOSSIER.iterdir()])

# Supprimer un fichier
(DOSSIER / "rapide.txt").unlink()

# ⚠️ Lire un fichier qui n'existe pas -> FileNotFoundError (on gère ça au chapitre 15) :
# open("inexistant.txt")


# ---------------------------------------------------------------------------
# 4. LES FICHIERS CSV (Comma-Separated Values)
# ---------------------------------------------------------------------------
# Un CSV est un tableau en texte : une ligne = une ligne du tableau,
# les colonnes sont séparées par des virgules (ou des ; en France).
# Excel et LibreOffice savent les ouvrir.
chemin_csv = DOSSIER / "eleves.csv"

eleves = [
    {"nom": "Alice", "age": 17, "moyenne": 15.5},
    {"nom": "Bob", "age": 18, "moyenne": 12.0},
    {"nom": "Chloé", "age": 16, "moyenne": 17.25},
]

# Écrire avec DictWriter (à partir de dictionnaires)
with open(chemin_csv, "w", newline="", encoding="utf-8") as f:   # newline="" est requis pour csv
    writer = csv.DictWriter(f, fieldnames=["nom", "age", "moyenne"])
    writer.writeheader()               # la ligne d'en-tête : nom,age,moyenne
    writer.writerows(eleves)

print("--- Contenu brut du CSV ---")
print(chemin_csv.read_text(encoding="utf-8"))

# Lire avec DictReader -> chaque ligne devient un dictionnaire
with open(chemin_csv, newline="", encoding="utf-8") as f:
    for ligne in csv.DictReader(f):
        # ⚠️ Tout est lu comme du TEXTE : il faut convertir les nombres
        print(f"{ligne['nom']} a {int(ligne['age'])} ans, moyenne {float(ligne['moyenne']):.1f}")

# Version "listes" avec csv.reader / csv.writer
with open(chemin_csv, newline="", encoding="utf-8") as f:
    lecteur = csv.reader(f)
    en_tete = next(lecteur)            # première ligne
    print("Colonnes :", en_tete)
    for ligne in lecteur:
        print(ligne)                   # ['Alice', '17', '15.5']


# ---------------------------------------------------------------------------
# 5. LES FICHIERS JSON (JavaScript Object Notation)
# ---------------------------------------------------------------------------
# JSON est LE format d'échange de données sur le web. Il ressemble beaucoup
# aux dict/listes Python :
#   Python dict  <-> JSON objet {}
#   Python list  <-> JSON tableau []
#   str, int, float, True/False, None <-> string, number, true/false, null
chemin_json = DOSSIER / "config.json"

config = {
    "joueur": "Alice",
    "niveau": 7,
    "son_actif": True,
    "meilleurs_scores": [1200, 980, 750],
    "options": {"langue": "fr", "difficulte": "difficile"},
    "dernier_bonus": None,
}

# Écrire (sérialiser) : json.dump(objet, fichier)
with open(chemin_json, "w", encoding="utf-8") as f:
    json.dump(config, f, indent=2, ensure_ascii=False)   # indent = joli ; ensure_ascii=False garde les accents

print("--- Contenu du JSON ---")
print(chemin_json.read_text(encoding="utf-8"))

# Lire (désérialiser) : json.load(fichier) -> on récupère un vrai dict Python !
with open(chemin_json, encoding="utf-8") as f:
    charge = json.load(f)
print(charge["options"]["langue"], charge["meilleurs_scores"][0], type(charge))

# Versions "chaîne de caractères" (sans fichier) : dumps / loads (s = string)
texte_json = json.dumps({"a": 1, "b": [1, 2]})
print(texte_json, type(texte_json))
print(json.loads('{"x": 10, "ok": true}'))

# ⚠️ Un tuple devient une liste en JSON, et les clés deviennent toujours des str.
# ⚠️ Les objets de tes propres classes ne sont pas convertibles directement (voir chap. 22).

print("Fin du chapitre 14 ✅")

# ---------------------------------------------------------------------------
# RÉSUMÉ
# ---------------------------------------------------------------------------
# - with open(chemin, mode, encoding="utf-8") as f:   -> fermeture automatique
# - modes "r", "w" (écrase !), "a" (ajoute), "x"
# - f.read(), for ligne in f, f.write(texte)
# - pathlib.Path : / pour les chemins, exists(), read_text(), write_text()
# - csv.DictReader / DictWriter (newline="")
# - json.dump / json.load (fichier), json.dumps / json.loads (chaîne)
