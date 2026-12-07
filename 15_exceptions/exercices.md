# Exercices — Chapitre 15

1. Écris `demander_entier(message)` qui redemande tant que la saisie n'est pas un entier valide (avec `try/except`).
2. Écris `lire_fichier(chemin)` qui renvoie le contenu, ou affiche un message clair si le fichier n'existe pas.
3. Écris `acceder(liste, index)` qui renvoie `None` au lieu de lever une `IndexError`.
4. Écris `definir_age(age)` qui lève une `ValueError` si l'âge est négatif ou supérieur à 150.
5. Crée une exception `MotDePasseTropCourt` et lève-la dans une fonction `verifier_mdp(mdp)` si le mot de passe fait moins de 8 caractères.
6. Que s'affiche-t-il ? Devine avant de tester :
   ```python
   try:
       print("A")
       x = 1 / 0
       print("B")
   except ZeroDivisionError:
       print("C")
   else:
       print("D")
   finally:
       print("E")
   ```
