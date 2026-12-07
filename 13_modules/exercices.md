# Exercices — Chapitre 13

1. Simule 10 000 lancers de dé avec `random` et affiche combien de fois chaque face est sortie (`Counter`).
2. Affiche ton âge exact en jours avec `datetime.date`.
3. Crée un module `conversions.py` avec `km_vers_miles()` et `celsius_vers_fahrenheit()`, puis importe-le depuis un autre fichier.
4. Ajoute un bloc `if __name__ == "__main__":` dans `conversions.py` pour tester tes fonctions.
5. Avec `pathlib`, liste tous les fichiers `cours.py` du projet (indice : `Path(".").glob("*/cours.py")`).
6. Avec `itertools.combinations`, affiche toutes les équipes de 2 possibles parmi `["Alice", "Bob", "Chloé", "David"]`.
7. Mesure avec `time.perf_counter()` ce qui est le plus rapide : `x in liste` ou `x in set` sur 1 million d'éléments.
