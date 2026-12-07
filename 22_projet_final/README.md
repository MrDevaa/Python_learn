# 🏆 Projet final — Gestion d'une bibliothèque

Ce projet rassemble **tout** ce que tu as appris, dans une vraie application
découpée en plusieurs fichiers, comme dans un projet professionnel.

## ▶️ Lancer

```bash
python 22_projet_final/main.py          # l'application
python -m unittest discover 22_projet_final/tests -v   # les tests automatiques
```

## 📁 Architecture

```
22_projet_final/
├── main.py                  # point d'entrée : lance l'interface
├── bibliotheque/            # le PACKAGE de l'application (chapitre 13)
│   ├── __init__.py          # rend le dossier importable + exporte l'essentiel
│   ├── modeles.py           # les données : dataclasses + Enum (chap. 21)
│   ├── exceptions.py        # nos propres exceptions (chap. 15)
│   ├── depot.py             # sauvegarde / chargement JSON (chap. 14)
│   ├── services.py          # la logique métier : la classe Bibliotheque (chap. 17-20)
│   └── interface.py         # le menu en ligne de commande (chap. 5-7)
├── tests/
│   └── test_bibliotheque.py # tests automatiques avec unittest
└── donnees/                 # créé automatiquement : le fichier JSON de sauvegarde
```

### Pourquoi découper ainsi ? (séparation des responsabilités)

| Couche | Fichier | Sait faire | Ne sait PAS faire |
|---|---|---|---|
| Modèles | `modeles.py` | Représenter un livre, un membre, un emprunt | Afficher, sauvegarder |
| Dépôt | `depot.py` | Lire/écrire le JSON | Les règles d'emprunt |
| Services | `services.py` | Les règles : max 3 emprunts, retards, amendes... | `input()` / `print()` |
| Interface | `interface.py` | Dialoguer avec l'utilisateur | Les règles métier |

👉 Résultat : on pourrait remplacer l'interface texte par un site web, ou le JSON par une
base de données, **sans toucher** aux autres fichiers. Et la logique se teste facilement.

## ✅ Fonctionnalités

- Ajouter, rechercher, lister des livres (par titre, auteur, genre)
- Inscrire des membres
- Emprunter / rendre un livre (max 3 emprunts par membre, 14 jours)
- Calcul automatique des retards et des amendes (0,20 €/jour)
- Statistiques (livres les plus empruntés, taux d'occupation...)
- Sauvegarde automatique en JSON

## 📚 Notions utilisées

| Notion | Où ? |
|---|---|
| Variables, conditions, boucles, f-strings | partout |
| Listes, dicts, sets, tuples | `services.py` |
| Fonctions, lambda, `sorted(key=...)` | `services.py`, `interface.py` |
| Modules et packages | toute l'architecture |
| Fichiers JSON, `pathlib` | `depot.py` |
| Exceptions personnalisées | `exceptions.py` |
| Compréhensions, générateurs | `services.py` |
| Classes, propriétés, méthodes de classe | `modeles.py`, `services.py` |
| Héritage (exceptions), polymorphisme | `exceptions.py` |
| Méthodes spéciales (`__len__`, `__contains__`, `__iter__`) | `services.py` |
| `@dataclass`, `Enum` | `modeles.py` |
| Tests automatiques (`unittest`) | `tests/` |

## 💡 Pour aller plus loin

1. Ajouter des **réservations** : un membre peut réserver un livre déjà emprunté.
2. Ajouter plusieurs **exemplaires** d'un même livre.
3. Exporter un rapport CSV des retards.
4. Remplacer `depot.py` par une base SQLite (module `sqlite3`, inclus dans Python).
5. Créer une interface web avec Flask ou FastAPI (`pip install flask`).
