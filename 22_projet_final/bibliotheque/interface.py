"""
L'INTERFACE en ligne de commande : la seule partie qui fait des print() et des input().

Elle traduit les choix de l'utilisateur en appels à la classe Bibliotheque,
et transforme les exceptions métier en messages lisibles.
"""

from __future__ import annotations

from .exceptions import BibliothequeErreur
from .modeles import Genre
from .services import Bibliotheque

LIGNE = "─" * 60


def titre(texte: str) -> None:
    print(f"\n{LIGNE}\n  {texte}\n{LIGNE}")


def demander(message: str, obligatoire: bool = True) -> str:
    while True:
        valeur = input(f"  {message} : ").strip()
        if valeur or not obligatoire:
            return valeur
        print("  ⚠️  Ce champ est obligatoire.")


def demander_entier(message: str) -> int:
    while True:
        try:
            return int(demander(message))
        except ValueError:
            print("  ⚠️  Merci de taper un nombre entier.")


def choisir_genre() -> Genre:
    genres = list(Genre)
    for i, g in enumerate(genres, start=1):
        print(f"    {i}. {g.value}")
    while True:
        n = demander_entier("Genre (numéro)")
        if 1 <= n <= len(genres):
            return genres[n - 1]
        print("  ⚠️  Numéro invalide.")


class InterfaceConsole:
    def __init__(self, bibliotheque: Bibliotheque):
        self.biblio = bibliotheque
        # Dictionnaire choix -> (libellé, méthode) : ajouter une action = ajouter une ligne
        self.actions = {
            "1": ("Lister les livres", self.lister_livres),
            "2": ("Rechercher un livre", self.rechercher),
            "3": ("Ajouter un livre", self.ajouter_livre),
            "4": ("Lister les membres", self.lister_membres),
            "5": ("Inscrire un membre", self.inscrire_membre),
            "6": ("Emprunter un livre", self.emprunter),
            "7": ("Rendre un livre", self.rendre),
            "8": ("Voir les retards", self.voir_retards),
            "9": ("Statistiques", self.statistiques),
        }

    # ------------------------------------------------------------------
    def lancer(self) -> None:
        print(f"\n📚 Bienvenue à la {self.biblio.nom} !")
        while True:
            titre(f"MENU — {len(self.biblio)} livres, {len(self.biblio.livres_disponibles())} disponibles")
            for cle, (libelle, _) in self.actions.items():
                print(f"  [{cle}] {libelle}")
            print("  [0] Quitter")
            choix = input("\n  Ton choix : ").strip()

            if choix == "0":
                print("\n👋 Les données sont sauvegardées. À bientôt !")
                return
            action = self.actions.get(choix)
            if action is None:
                print("  ⚠️  Choix inconnu.")
                continue
            try:
                action[1]()                          # on appelle la méthode associée
            except BibliothequeErreur as e:          # toutes nos erreurs métier
                print(f"  ❌ {e}")
            except ValueError as e:                  # erreurs de validation
                print(f"  ❌ {e}")

    # ------------------------------------------------------------------
    def _afficher_livres(self, livres) -> None:
        if not livres:
            print("  (aucun livre)")
            return
        print(f"  {'ISBN':<15}{'Titre':<32}{'Auteur':<22}{'Genre':<16}État")
        for l in livres:
            etat = "✅ dispo" if self.biblio.est_disponible(l.isbn) else "📕 emprunté"
            print(f"  {l.isbn:<15}{l.titre[:30]:<32}{l.auteur[:20]:<22}{l.genre.value:<16}{etat}")

    def lister_livres(self) -> None:
        titre("📖 CATALOGUE")
        self._afficher_livres(list(self.biblio))

    def rechercher(self) -> None:
        titre("🔍 RECHERCHE")
        texte = demander("Titre ou auteur (vide = tout)", obligatoire=False)
        filtrer = demander("Filtrer par genre ? (o/n)", obligatoire=False).lower() == "o"
        genre = choisir_genre() if filtrer else None
        self._afficher_livres(self.biblio.rechercher(texte, genre))

    def ajouter_livre(self) -> None:
        titre("➕ NOUVEAU LIVRE")
        livre = self.biblio.ajouter_livre(
            isbn=demander("ISBN"),
            titre=demander("Titre"),
            auteur=demander("Auteur"),
            annee=demander_entier("Année de publication"),
            genre=choisir_genre(),
        )
        print(f"  ✅ Ajouté : {livre}")

    def lister_membres(self) -> None:
        titre("👥 MEMBRES")
        for m in self.biblio.membres():
            nb = len(self.biblio.emprunts_en_cours(m.identifiant))
            print(f"  {m.identifiant}  {m.nom:<22}{m.email:<28}{nb} emprunt(s) en cours")

    def inscrire_membre(self) -> None:
        titre("📝 INSCRIPTION")
        membre = self.biblio.inscrire(demander("Nom complet"), demander("Email"))
        print(f"  ✅ {membre.nom} est inscrit(e) avec l'identifiant {membre.identifiant}")

    def emprunter(self) -> None:
        titre("📤 EMPRUNT")
        emprunt = self.biblio.emprunter(demander("ISBN du livre"), demander("Identifiant du membre (ex : M001)"))
        livre = self.biblio.livre(emprunt.isbn)
        print(f"  ✅ « {livre.titre} » emprunté. À rendre avant le {emprunt.date_limite:%d/%m/%Y}.")

    def rendre(self) -> None:
        titre("📥 RETOUR")
        emprunt = self.biblio.rendre(demander("ISBN du livre"))
        if emprunt.amende():
            print(f"  ⚠️  Retour avec {emprunt.jours_de_retard()} jour(s) de retard : amende de {emprunt.amende():.2f} €")
        else:
            print("  ✅ Livre rendu à temps, merci !")

    def voir_retards(self) -> None:
        titre("⏰ RETARDS")
        retards = self.biblio.retards()
        if not retards:
            print("  🎉 Aucun retard !")
        for emprunt, jours, amende in retards:
            livre = self.biblio.livre(emprunt.isbn)
            membre = self.biblio.membre(emprunt.identifiant_membre)
            print(f"  {membre.nom:<20} « {livre.titre[:28]} »  {jours} j de retard  →  {amende:.2f} €")

    def statistiques(self) -> None:
        titre("📊 STATISTIQUES")
        s = self.biblio.statistiques()
        print(f"  Livres : {s['livres']}   Membres : {s['membres']}   Emprunts (total) : {s['emprunts_total']}")
        print(f"  Taux d'occupation : {s['taux_occupation']:.0%}")
        print("\n  Répartition par genre :")
        for genre, nb in s["par_genre"].most_common():
            print(f"    {genre:<16} {'█' * nb} {nb}")
        print("\n  🏆 Livres les plus empruntés :")
        for l in s["top_livres"]:
            print(f"    {l.nb_emprunts:>3} × {l.titre}")
        print("\n  📖 Lecteurs les plus actifs :")
        for identifiant, nb in s["lecteurs_actifs"]:
            print(f"    {nb:>3} × {self.biblio.membre(identifiant).nom}")
