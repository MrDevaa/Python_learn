# Exercices — Chapitre 21

1. Réécris la classe `Rectangle` du chapitre 17 en `@dataclass` avec ses méthodes `aire()` et `perimetre()`.
2. Crée une dataclass `Livre(titre, auteur, annee)` avec `order=True` et trie une liste de livres.
3. Crée un `Enum` `Couleur` (ROUGE, ORANGE, VERT) avec une méthode `suivante()` pour simuler un feu tricolore.
4. Crée une classe abstraite `Notification` avec une méthode abstraite `envoyer(message)`, puis `Email`, `SMS` et `Push` qui l'implémentent.
5. Crée une classe `Commande` qui reçoit une `Notification` dans son constructeur (injection de dépendance) et l'utilise quand la commande est expédiée.
6. Crée une dataclass `frozen=True` `Coordonnees(lat, lon)` et utilise-la comme clé dans un dictionnaire de villes.
