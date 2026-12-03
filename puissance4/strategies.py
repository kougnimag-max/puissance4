"""Les stratégies d'IA : interchangeables, car elles respectent le même contrat."""
import random
from typing import Protocol

from puissance4.plateau import Plateau


class StrategieIA(Protocol):
    def choisir(self, plateau: Plateau, mon_jeton: str, jeton_adverse: str) -> int: ...


class StrategieAleatoire:
    """Joue une colonne libre au hasard."""

    def __init__(self, rng=random):
        self._rng = rng                      # injecté : testable (jour 3)

    def choisir(self, plateau, mon_jeton, jeton_adverse):
        return self._rng.choice(plateau.colonnes_jouables())


class StrategieBloqueuse:
    """Gagne si elle le peut, sinon bloque l'adversaire, sinon joue au hasard."""

    def __init__(self, rng=random):
        self._secours = StrategieAleatoire(rng)   # composition

    def choisir(self, plateau, mon_jeton, jeton_adverse):
        for jeton in (mon_jeton, jeton_adverse):  # d'abord gagner, puis bloquer
            colonne = self._coup_gagnant(plateau, jeton)
            if colonne is not None:
                return colonne
        return self._secours.choisir(plateau, mon_jeton, jeton_adverse)

    @staticmethod
    def _coup_gagnant(plateau, jeton):
        """Essaie chaque colonne, puis annule le coup : le plateau reste intact."""
        for colonne in plateau.colonnes_jouables():
            plateau.poser(colonne, jeton)
            gagne = plateau.aligne_quatre(jeton)
            plateau.retirer(colonne)
            if gagne:
                return colonne
        return None