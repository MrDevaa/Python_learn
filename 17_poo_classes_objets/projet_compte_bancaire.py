"""
PROJET 17 — BANQUE : COMPTES BANCAIRES EN POO
=============================================
Objectif : modéliser une petite banque avec deux classes :
  - CompteBancaire : titulaire, solde, historique ; déposer, retirer, virer
  - Banque         : gère plusieurs comptes

Notions utilisées : classes, __init__, self, attributs, méthodes, objets qui
                    contiennent d'autres objets, __str__, exceptions
"""

from datetime import datetime


class CompteBancaire:
    def __init__(self, numero, titulaire, solde_initial=0.0, decouvert_autorise=0.0):
        self.numero = numero
        self.titulaire = titulaire
        self.solde = solde_initial
        self.decouvert_autorise = decouvert_autorise
        self.historique = []                    # liste de tuples (date, libellé, montant)
        if solde_initial:
            self._noter("Dépôt initial", solde_initial)

    def _noter(self, libelle, montant):
        """Méthode "interne" (le _ est une convention, voir chapitre 18)."""
        self.historique.append((datetime.now(), libelle, montant))

    def deposer(self, montant):
        if montant <= 0:
            raise ValueError("Le montant d'un dépôt doit être positif")
        self.solde += montant
        self._noter("Dépôt", montant)

    def retirer(self, montant):
        if montant <= 0:
            raise ValueError("Le montant d'un retrait doit être positif")
        if self.solde - montant < -self.decouvert_autorise:
            raise ValueError(f"Fonds insuffisants (solde {self.solde:.2f} €, découvert max {self.decouvert_autorise:.2f} €)")
        self.solde -= montant
        self._noter("Retrait", -montant)

    def virer(self, destinataire, montant):
        """Virement vers un autre objet CompteBancaire."""
        self.retirer(montant)                   # si ça échoue, l'exception arrête tout : pas de virement
        destinataire.deposer(montant)
        # on corrige les libellés pour plus de clarté
        self.historique[-1] = (self.historique[-1][0], f"Virement vers {destinataire.titulaire}", -montant)
        destinataire.historique[-1] = (destinataire.historique[-1][0], f"Virement de {self.titulaire}", montant)

    def releve(self):
        print(f"\n📄 Relevé du compte {self.numero} — {self.titulaire}")
        print("-" * 55)
        for date, libelle, montant in self.historique:
            print(f"{date:%d/%m %H:%M}  {libelle:<30} {montant:>+10.2f} €")
        print("-" * 55)
        print(f"{'SOLDE':<42}{self.solde:>10.2f} €")

    def __str__(self):
        return f"[{self.numero}] {self.titulaire:<10} {self.solde:>10.2f} €"


class Banque:
    def __init__(self, nom):
        self.nom = nom
        self.comptes = {}                       # numéro -> objet CompteBancaire
        self._prochain_numero = 1001

    def ouvrir_compte(self, titulaire, depot=0.0, decouvert=0.0):
        numero = f"FR{self._prochain_numero}"
        self._prochain_numero += 1
        compte = CompteBancaire(numero, titulaire, depot, decouvert)
        self.comptes[numero] = compte
        return compte

    def trouver(self, numero):
        compte = self.comptes.get(numero.upper())
        if compte is None:
            raise KeyError(f"Compte {numero} introuvable")
        return compte

    def total_depots(self):
        return sum(c.solde for c in self.comptes.values())

    def afficher(self):
        print(f"\n🏦 {self.nom} — {len(self.comptes)} compte(s)")
        for compte in self.comptes.values():
            print("  ", compte)                 # utilise __str__
        print(f"   Total des dépôts : {self.total_depots():.2f} €")


def demander_montant(message):
    try:
        return float(input(message).replace(",", "."))
    except ValueError:
        print("  ⚠️  Montant invalide")
        return None


def main():
    banque = Banque("Banque Python")
    # Quelques comptes de démonstration
    alice = banque.ouvrir_compte("Alice", 1500, decouvert=200)
    bob = banque.ouvrir_compte("Bob", 300)
    alice.virer(bob, 250)
    bob.retirer(40)

    while True:
        banque.afficher()
        print("\n[1] Ouvrir un compte  [2] Dépôt  [3] Retrait  [4] Virement  [5] Relevé  [0] Quitter")
        choix = input("Choix : ").strip()
        try:
            if choix == "1":
                nom = input("Titulaire : ").strip().title()
                montant = demander_montant("Dépôt initial : ") or 0
                compte = banque.ouvrir_compte(nom, montant)
                print(f"  ✅ Compte {compte.numero} ouvert pour {nom}")
            elif choix in ("2", "3"):
                compte = banque.trouver(input("Numéro de compte : ").strip())
                montant = demander_montant("Montant : ")
                if montant is not None:
                    if choix == "2":
                        compte.deposer(montant)
                    else:
                        compte.retirer(montant)
                    print(f"  ✅ Nouveau solde : {compte.solde:.2f} €")
            elif choix == "4":
                source = banque.trouver(input("Compte à débiter : ").strip())
                cible = banque.trouver(input("Compte à créditer : ").strip())
                montant = demander_montant("Montant : ")
                if montant is not None:
                    source.virer(cible, montant)
                    print("  ✅ Virement effectué")
            elif choix == "5":
                banque.trouver(input("Numéro de compte : ").strip()).releve()
            elif choix == "0":
                break
        except (ValueError, KeyError) as e:
            print(f"  ❌ {e}")


if __name__ == "__main__":
    main()

# ---------------------------------------------------------------------------
# 💡 AMÉLIORATIONS POSSIBLES :
#   1. Ajouter une méthode appliquer_interets(taux) pour un compte épargne.
#   2. Interdire plus de 3 retraits par jour.
#   3. Après le chapitre 18 : protéger le solde avec une propriété (lecture seule).
#   4. Après le chapitre 19 : créer CompteEpargne et CompteCourant qui héritent de CompteBancaire.
# ---------------------------------------------------------------------------
