"""
PROJET 18 — MAISON CONNECTÉE : THERMOSTATS INTELLIGENTS
=======================================================
Objectif : simuler des thermostats pièce par pièce.
  - La consigne est protégée par une propriété (bornes 7 °C - 30 °C).
  - Le mode (confort / éco / hors-gel) est validé.
  - La température actuelle évolue vers la consigne à chaque "tour" de simulation.
  - Un compteur de classe suit le nombre de thermostats installés.
  - Un constructeur alternatif crée un thermostat depuis une config texte.

Notions utilisées : @property + setter, attributs privés/protégés, attributs de classe,
                    @classmethod, @staticmethod, validation par exceptions
"""

import random


class Thermostat:
    # --- Attributs de classe (partagés) ---
    TEMP_MIN = 7.0
    TEMP_MAX = 30.0
    MODES = {"confort": 21.0, "eco": 18.0, "hors-gel": 8.0}
    nb_installes = 0

    def __init__(self, piece, consigne=20.0, temperature_actuelle=None):
        self.piece = piece
        self._consigne = None
        self.consigne = consigne                       # passe par le setter (validation)
        self._temperature = temperature_actuelle if temperature_actuelle is not None else random.uniform(14, 19)
        self._mode = "manuel"
        self.__journal = []                            # privé : seul l'objet l'écrit
        Thermostat.nb_installes += 1

    # --- Propriétés ---------------------------------------------------------
    @property
    def consigne(self):
        return self._consigne

    @consigne.setter
    def consigne(self, valeur):
        valeur = float(valeur)
        if not self.TEMP_MIN <= valeur <= self.TEMP_MAX:
            raise ValueError(f"Consigne {valeur} °C hors limites ({self.TEMP_MIN}-{self.TEMP_MAX} °C)")
        self._consigne = round(valeur * 2) / 2         # arrondi au demi-degré
        self._mode = "manuel"

    @property
    def mode(self):
        return self._mode

    @mode.setter
    def mode(self, nom):
        nom = nom.lower()
        if nom not in self.MODES:
            raise ValueError(f"Mode inconnu. Modes possibles : {', '.join(self.MODES)}")
        self._consigne = self.MODES[nom]
        self._mode = nom

    @property
    def temperature(self):                             # lecture seule : c'est le capteur qui la mesure
        return round(self._temperature, 1)

    @property
    def chauffe(self):                                 # propriété calculée
        return self._temperature < self._consigne - 0.2

    @property
    def journal(self):
        return tuple(self.__journal)                   # on renvoie une COPIE immuable

    # --- Méthodes d'instance ---------------------------------------------------
    def tour_de_simulation(self, temperature_exterieure):
        """Fait évoluer la température d'un pas de temps."""
        if self.chauffe:
            self._temperature += 0.8                   # le radiateur chauffe
        else:
            # la pièce se refroidit doucement vers la température extérieure
            self._temperature -= (self._temperature - temperature_exterieure) * 0.05
        self.__journal.append(self.temperature)

    def __str__(self):
        icone = "🔥" if self.chauffe else "💤"
        return (f"{icone} {self.piece:<10} {self.temperature:>5.1f} °C  →  consigne {self.consigne:>4.1f} °C"
                f"  [{self.mode}]")

    # --- Méthodes de classe et statiques ---------------------------------------
    @classmethod
    def depuis_config(cls, ligne):
        """Crée un thermostat depuis une ligne de config 'Pièce:consigne'."""
        piece, consigne = ligne.split(":")
        return cls(piece.strip(), float(consigne))

    @classmethod
    def tous_en_mode(cls, thermostats, mode):
        for t in thermostats:
            t.mode = mode

    @staticmethod
    def conseil_economie(consigne):
        """Chaque degré en moins ≈ 7 % d'économie de chauffage (ordre de grandeur)."""
        degres_en_trop = max(0, consigne - 19)
        return f"Baisser à 19 °C économiserait environ {degres_en_trop * 7:.0f} % de chauffage."


def afficher(maison, temp_ext):
    print(f"\n🏠 MAISON — extérieur : {temp_ext:.1f} °C — {Thermostat.nb_installes} thermostat(s)")
    for i, t in enumerate(maison, start=1):
        print(f"  {i}. {t}")


def main():
    config = ["Salon:21", "Chambre:18", "Bureau:20", "Salle de bain:23"]
    maison = [Thermostat.depuis_config(ligne) for ligne in config]
    temp_ext = 5.0

    while True:
        afficher(maison, temp_ext)
        print("\n[1] Régler une consigne  [2] Changer de mode  [3] Mode pour toute la maison")
        print("[4] Simuler 1 heure  [5] Historique d'une pièce  [6] Conseil éco  [0] Quitter")
        choix = input("Choix : ").strip()
        try:
            if choix in ("1", "2", "5", "6"):
                t = maison[int(input("Numéro de la pièce : ")) - 1]
                if choix == "1":
                    t.consigne = input("Nouvelle consigne (°C) : ").replace(",", ".")
                elif choix == "2":
                    t.mode = input(f"Mode ({'/'.join(Thermostat.MODES)}) : ")
                elif choix == "5":
                    print(f"  Historique {t.piece} : {t.journal or 'aucune donnée'}")
                else:
                    print("  💡 " + Thermostat.conseil_economie(t.consigne))
            elif choix == "3":
                Thermostat.tous_en_mode(maison, input(f"Mode ({'/'.join(Thermostat.MODES)}) : "))
            elif choix == "4":
                for _ in range(6):                     # 6 tours de 10 minutes
                    temp_ext += random.uniform(-0.5, 0.5)
                    for t in maison:
                        t.tour_de_simulation(temp_ext)
                print("  ⏱️  Une heure s'est écoulée...")
            elif choix == "0":
                break
        except IndexError:
            print("  ❌ Numéro de pièce invalide")
        except ValueError as e:
            print(f"  ❌ {e}")


if __name__ == "__main__":
    main()

# ---------------------------------------------------------------------------
# 💡 AMÉLIORATIONS POSSIBLES :
#   1. Ajouter une propriété `consommation_kwh` qui augmente quand le radiateur chauffe.
#   2. Ajouter une programmation horaire (mode éco la nuit, confort le jour).
#   3. Après le chapitre 19 : une classe ThermostatSalleDeBain qui hérite et ajoute un mode "sèche-serviettes".
# ---------------------------------------------------------------------------
