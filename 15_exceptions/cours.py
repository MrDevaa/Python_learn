"""
CHAPITRE 15 — LES EXCEPTIONS (gérer les erreurs)
================================================

Ce que tu vas apprendre :
  1. Qu'est-ce qu'une exception ? Lire un traceback
  2. try / except : attraper une erreur
  3. Attraper plusieurs types d'erreurs
  4. else et finally
  5. raise : lever sa propre erreur
  6. Créer ses propres exceptions
  7. Bonnes pratiques (EAFP, ne pas tout attraper)
"""

# ---------------------------------------------------------------------------
# 1. QU'EST-CE QU'UNE EXCEPTION ?
# ---------------------------------------------------------------------------
# Une exception est une erreur qui survient PENDANT l'exécution.
# Si personne ne l'attrape, le programme s'arrête et affiche un "traceback" :
#
#   Traceback (most recent call last):
#     File "cours.py", line 3, in <module>
#       print(10 / 0)
#   ZeroDivisionError: division by zero
#
# 👉 Lis le traceback de BAS en HAUT : la dernière ligne donne le TYPE et le MESSAGE,
#    les lignes au-dessus disent OÙ (fichier + numéro de ligne).
#
# Les exceptions les plus courantes :
#   ValueError         int("abc")                 bonne type, mauvaise valeur
#   TypeError          "a" + 1                    mauvais type
#   ZeroDivisionError  1 / 0
#   IndexError         [1, 2][5]                  index hors limites
#   KeyError           {"a": 1}["b"]              clé absente
#   NameError          print(variable_inconnue)
#   AttributeError     "abc".push("d")            méthode/attribut inexistant
#   FileNotFoundError  open("inexistant.txt")
#   ImportError / ModuleNotFoundError             import d'un module absent


# ---------------------------------------------------------------------------
# 2. try / except : ATTRAPER UNE ERREUR
# ---------------------------------------------------------------------------
# On met le code "risqué" dans try. Si une erreur survient, Python saute dans except
# au lieu de planter.
try:
    resultat = 10 / 0
    print("Cette ligne n'est jamais atteinte")
except ZeroDivisionError:
    print("❌ Impossible de diviser par zéro !")

print("Le programme continue normalement ✅")

# Récupérer le message de l'erreur avec "as"
try:
    nombre = int("douze")
except ValueError as erreur:
    print(f"Erreur attrapée : {erreur}")
    print(f"Type : {type(erreur).__name__}")


# ---------------------------------------------------------------------------
# 3. PLUSIEURS TYPES D'ERREURS
# ---------------------------------------------------------------------------
def diviser(a, b):
    try:
        return float(a) / float(b)
    except ZeroDivisionError:
        print("  -> division par zéro")
    except ValueError:
        print(f"  -> '{a}' ou '{b}' n'est pas un nombre")
    except (TypeError, AttributeError) as e:      # plusieurs types dans un tuple
        print(f"  -> mauvais type : {e}")
    return None

print(diviser("10", "4"))
print(diviser("10", "0"))
print(diviser("dix", "2"))
print(diviser([1], 2))

# Exception attrape (presque) TOUTES les erreurs. À utiliser avec parcimonie,
# et en dernier, car elle peut cacher de vrais bugs.
try:
    {"a": 1}["b"]
except Exception as e:
    print(f"Une erreur inattendue : {type(e).__name__} {e}")

# ❌ À ne jamais faire : "except:" tout seul ou "except Exception: pass"
#    -> les erreurs disparaissent silencieusement et tu ne sauras jamais pourquoi ton
#       programme se comporte mal.


# ---------------------------------------------------------------------------
# 4. else ET finally
# ---------------------------------------------------------------------------
# try:      code risqué
# except:   exécuté SI une erreur survient
# else:     exécuté SI AUCUNE erreur n'est survenue
# finally:  exécuté DANS TOUS LES CAS (pour "nettoyer" : fermer une connexion, etc.)
def lire_age(texte):
    try:
        age = int(texte)
    except ValueError:
        print(f"  '{texte}' n'est pas un âge valide")
    else:
        print(f"  Âge enregistré : {age}")
    finally:
        print("  (vérification terminée)")

lire_age("25")
lire_age("vingt")


# ---------------------------------------------------------------------------
# 5. LE MOTIF CLASSIQUE : redemander jusqu'à une saisie valide
# ---------------------------------------------------------------------------
# (exemple non interactif ici : on simule les saisies avec une liste)
saisies_simulees = ["abc", "-5", "42"]
for saisie in saisies_simulees:          # dans un vrai programme : while True + input()
    try:
        valeur = int(saisie)
        if valeur < 0:
            raise ValueError("le nombre doit être positif")   # voir partie 6
    except ValueError as e:
        print(f"  Saisie '{saisie}' refusée : {e}")
    else:
        print(f"  Saisie '{saisie}' acceptée ✅")
        break

# Version réelle :
# while True:
#     try:
#         age = int(input("Âge : "))
#         break
#     except ValueError:
#         print("Merci de taper un nombre entier.")


# ---------------------------------------------------------------------------
# 6. raise : LEVER UNE EXCEPTION SOI-MÊME
# ---------------------------------------------------------------------------
# Quand ta fonction reçoit des données invalides, elle doit le SIGNALER
# plutôt que de renvoyer un résultat faux.
def retirer_argent(solde, montant):
    if montant <= 0:
        raise ValueError("Le montant doit être positif")
    if montant > solde:
        raise ValueError(f"Solde insuffisant ({solde} €) pour retirer {montant} €")
    return solde - montant

try:
    print(retirer_argent(100, 30))
    print(retirer_argent(100, 500))
except ValueError as e:
    print(f"Opération refusée : {e}")

# Relancer une exception après l'avoir journalisée :
try:
    try:
        int("x")
    except ValueError:
        print("Je note l'erreur dans un journal, puis je la relance...")
        raise                     # raise seul relance l'exception en cours
except ValueError:
    print("...et elle est attrapée plus haut.")


# ---------------------------------------------------------------------------
# 7. CRÉER SES PROPRES EXCEPTIONS
# ---------------------------------------------------------------------------
# On crée une classe qui hérite de Exception (les classes sont vues au chapitre 17,
# retiens juste la syntaxe pour l'instant).
class ErreurBancaire(Exception):
    """Erreur de base pour notre application bancaire."""

class SoldeInsuffisant(ErreurBancaire):
    def __init__(self, solde, montant):
        super().__init__(f"Solde de {solde} € insuffisant pour {montant} €")
        self.manque = montant - solde

def payer(solde, montant):
    if montant > solde:
        raise SoldeInsuffisant(solde, montant)
    return solde - montant

try:
    payer(50, 80)
except SoldeInsuffisant as e:
    print(f"💳 Paiement refusé : {e} (il manque {e.manque} €)")
except ErreurBancaire:
    print("Autre erreur bancaire")


# ---------------------------------------------------------------------------
# 8. assert : VÉRIFIER UNE HYPOTHÈSE PENDANT LE DÉVELOPPEMENT
# ---------------------------------------------------------------------------
def moyenne(notes):
    assert len(notes) > 0, "La liste de notes ne doit pas être vide"
    return sum(notes) / len(notes)

print(moyenne([10, 20]))
# moyenne([])  -> AssertionError: La liste de notes ne doit pas être vide
# ⚠️ assert sert à détecter des BUGS, pas à valider les saisies des utilisateurs
#    (les assert peuvent être désactivés avec python -O).


# ---------------------------------------------------------------------------
# BONNES PRATIQUES
# ---------------------------------------------------------------------------
# - Attrape des exceptions PRÉCISES (ValueError, KeyError...), pas tout
# - Garde le bloc try le plus COURT possible (seulement la ligne risquée)
# - Style Python "EAFP" : "il est plus facile de demander pardon que la permission"
#     try:
#         valeur = dico[cle]
#     except KeyError:
#         ...
#   plutôt que de tout vérifier avant ("LBYL" : Look Before You Leap).
#   Les deux sont acceptables, choisis le plus lisible.
# - Pour les fichiers, with ... gère déjà le "finally" à ta place.

print("Fin du chapitre 15 ✅")

# ---------------------------------------------------------------------------
# RÉSUMÉ
# ---------------------------------------------------------------------------
# - try: ... except TypeErreur as e: ... else: ... finally: ...
# - raise ValueError("message") pour signaler un problème
# - class MonErreur(Exception): pass  pour une exception personnalisée
# - attrape des erreurs précises, ne les cache jamais avec "except: pass"
