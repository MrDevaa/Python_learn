"""
CHAPITRE 11 — LES FONCTIONS
===========================

Ce que tu vas apprendre :
  1. Définir et appeler une fonction (def)
  2. Paramètres et arguments
  3. return : renvoyer un résultat
  4. Valeurs par défaut et arguments nommés
  5. *args et **kwargs (nombre variable d'arguments)
  6. Docstrings et annotations de type
  7. Bonnes pratiques (une fonction = une tâche)
"""

# ---------------------------------------------------------------------------
# 1. POURQUOI DES FONCTIONS ?
# ---------------------------------------------------------------------------
# Une fonction est un bloc de code RÉUTILISABLE auquel on donne un nom.
# Avantages :
#   - on évite de copier-coller le même code (principe DRY : Don't Repeat Yourself)
#   - on découpe un gros problème en petits morceaux faciles à comprendre
#   - on peut tester chaque morceau séparément
#
# Tu en utilises déjà : print(), len(), input(), sorted()...

def dire_bonjour():                 # DÉFINITION (ne fait rien tout de suite)
    print("Bonjour !")
    print("Bienvenue dans le chapitre des fonctions.")

dire_bonjour()                      # APPEL : maintenant le code s'exécute
dire_bonjour()                      # on peut l'appeler autant de fois qu'on veut

# ⚠️ Une fonction doit être DÉFINIE AVANT d'être appelée (le fichier est lu de haut en bas).


# ---------------------------------------------------------------------------
# 2. PARAMÈTRES ET ARGUMENTS
# ---------------------------------------------------------------------------
# Paramètre = la variable dans la définition (prenom)
# Argument  = la valeur donnée à l'appel ("Alice")
def saluer(prenom):
    print(f"Salut {prenom} !")

saluer("Alice")
saluer("Bob")

def presenter(prenom, age):
    print(f"{prenom} a {age} ans.")

presenter("Chloé", 28)              # arguments POSITIONNELS (l'ordre compte)
presenter(age=40, prenom="David")   # arguments NOMMÉS (l'ordre ne compte plus)


# ---------------------------------------------------------------------------
# 3. return : RENVOYER UN RÉSULTAT
# ---------------------------------------------------------------------------
# print AFFICHE une valeur ; return la RENVOIE pour qu'on puisse l'utiliser.
def carre(x):
    return x * x

resultat = carre(5)                 # on récupère la valeur
print(resultat)                     # 25
print(carre(3) + carre(4))          # 25 -> on peut combiner les appels

# return arrête immédiatement la fonction :
def est_pair(n):
    if n % 2 == 0:
        return True
    return False                    # (ou plus simplement : return n % 2 == 0)

print(est_pair(10), est_pair(7))

# Sans return, une fonction renvoie None :
def sans_retour():
    x = 1 + 1

print(sans_retour())                # None

# Renvoyer plusieurs valeurs (un tuple) :
def stats(nombres):
    return min(nombres), max(nombres), sum(nombres) / len(nombres)

mini, maxi, moyenne = stats([4, 8, 15, 16, 23, 42])
print(f"min={mini} max={maxi} moyenne={moyenne:.2f}")


# ---------------------------------------------------------------------------
# 4. VALEURS PAR DÉFAUT
# ---------------------------------------------------------------------------
def commander(plat, quantite=1, boisson="eau"):
    print(f"{quantite} x {plat} avec {boisson}")

commander("pizza")                          # 1 x pizza avec eau
commander("burger", 2)                      # 2 x burger avec eau
commander("salade", boisson="jus")          # on ne précise que ce qu'on veut

# ⚠️ PIÈGE CLASSIQUE : ne JAMAIS mettre une liste/dict vide comme valeur par défaut.
def ajouter_mauvais(element, liste=[]):     # la MÊME liste est réutilisée à chaque appel !
    liste.append(element)
    return liste

print(ajouter_mauvais("a"))   # ['a']
print(ajouter_mauvais("b"))   # ['a', 'b']  😱

def ajouter_bon(element, liste=None):       # ✅ la bonne façon
    if liste is None:
        liste = []
    liste.append(element)
    return liste

print(ajouter_bon("a"))       # ['a']
print(ajouter_bon("b"))       # ['b']  ✅


# ---------------------------------------------------------------------------
# 5. *args ET **kwargs
# ---------------------------------------------------------------------------
# *args : accepte N'IMPORTE QUEL NOMBRE d'arguments positionnels -> un tuple
def somme(*nombres):
    total = 0
    for n in nombres:
        total += n
    return total

print(somme(1, 2))              # 3
print(somme(1, 2, 3, 4, 5))     # 15
print(somme())                  # 0

# **kwargs : accepte n'importe quels arguments NOMMÉS -> un dict
def fiche(**infos):
    for cle, valeur in infos.items():
        print(f"  {cle} : {valeur}")

fiche(nom="Alice", ville="Paris", metier="dev")

# On peut tout combiner (dans cet ordre) :
def exemple(a, b=2, *args, **kwargs):
    print(a, b, args, kwargs)

exemple(1, 3, 4, 5, x=10)       # 1 3 (4, 5) {'x': 10}

# L'étoile marche aussi dans l'autre sens : "déballer" une liste/dict dans un appel
valeurs = [3, 7]
print(carre(*valeurs[:1]))      # équivaut à carre(3)
options = {"quantite": 3, "boisson": "soda"}
commander("tacos", **options)   # équivaut à commander("tacos", quantite=3, boisson="soda")

# Paramètres "keyword-only" (après *) : obligatoirement nommés
def connexion(utilisateur, *, mot_de_passe):
    print(f"Connexion de {utilisateur}")

connexion("alice", mot_de_passe="1234")     # connexion("alice", "1234") -> TypeError


# ---------------------------------------------------------------------------
# 6. DOCSTRINGS ET ANNOTATIONS DE TYPE
# ---------------------------------------------------------------------------
def calculer_prix_ttc(prix_ht: float, taux_tva: float = 0.20) -> float:
    """Calcule le prix TTC à partir du prix HT.

    Args:
        prix_ht: le prix hors taxes, en euros.
        taux_tva: le taux de TVA (0.20 = 20 %).

    Returns:
        Le prix toutes taxes comprises, arrondi au centime.
    """
    return round(prix_ht * (1 + taux_tva), 2)

print(calculer_prix_ttc(100))
print(calculer_prix_ttc(100, 0.055))
# La docstring est accessible avec help() ou .__doc__ :
print(calculer_prix_ttc.__doc__.splitlines()[0])

# Annotations modernes (Python 3.10+) :
def premier_element(elements: list[str]) -> str | None:
    return elements[0] if elements else None

print(premier_element(["a", "b"]), premier_element([]))


# ---------------------------------------------------------------------------
# 7. LES FONCTIONS SONT DES OBJETS
# ---------------------------------------------------------------------------
# On peut les mettre dans une variable, une liste, ou les passer en argument !
def doubler(x):
    return x * 2

def appliquer(fonction, valeur):
    return fonction(valeur)

print(appliquer(doubler, 21))     # 42
print(appliquer(carre, 9))        # 81

operations = {"double": doubler, "carré": carre}
for nom, f in operations.items():
    print(f"{nom}(6) = {f(6)}")


# ---------------------------------------------------------------------------
# BONNES PRATIQUES
# ---------------------------------------------------------------------------
# - Un nom de fonction = un VERBE en snake_case : calculer_total, envoyer_email
# - Une fonction fait UNE seule chose, et la fait bien
# - Préfère return à print dans les fonctions de calcul (plus réutilisable)
# - Moins de 20-30 lignes par fonction, idéalement
# - Le point d'entrée d'un programme s'écrit souvent ainsi :

def main():
    print("Programme principal")

if __name__ == "__main__":    # vrai seulement si on lance CE fichier directement (chap. 13)
    main()

print("Fin du chapitre 11 ✅")

# ---------------------------------------------------------------------------
# RÉSUMÉ
# ---------------------------------------------------------------------------
# - def nom(params): ... return valeur
# - arguments positionnels / nommés, valeurs par défaut (jamais [] ou {} !)
# - *args -> tuple, **kwargs -> dict
# - docstring """...""" et annotations : def f(x: int) -> str:
# - une fonction peut être passée en argument à une autre
