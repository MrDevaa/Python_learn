# Exercices — Chapitre 20

1. Crée une classe `Fraction(numerateur, denominateur)` avec `__repr__`, `__add__`, `__mul__` et `__eq__` (simplifie avec `math.gcd`).
2. Ajoute à `Fraction` les comparaisons (`__lt__` + `@total_ordering`) puis trie une liste de fractions.
3. Crée une classe `Duree(minutes)` qui s'affiche `1h05` avec `__str__` et qu'on peut additionner.
4. Crée une classe `Pile` (stack) avec `empiler()`, `depiler()`, `__len__`, `__bool__` et `__repr__`.
5. Crée une classe `Matrice2x2` avec `__add__`, `__mul__` (produit matriciel) et `__getitem__` pour `m[0][1]`.
6. Crée un gestionnaire de contexte `DossierTemporaire` qui affiche « entrée » et « sortie » dans `__enter__` / `__exit__`.
