"""Les joueurs : un contrat commun, deux façons de choisir une colonne."""
from abc import ABC, abstractmethod


class Joueur(ABC):
    def __init__(self, nom: str, jeton: str):
        if not nom:
            raise ValueError("Un joueur doit avoir un nom")
        self._nom = nom
        self._jeton = jeton

    @property
    def nom(self) -> str:
        return self._nom

    @property
    def jeton(self) -> str:
        return self._jeton

    @abstractmethod
    def choisir_colonne(self, plateau, jeton_adverse: str) -> int:
        """Chaque type de joueur choisit à sa façon."""

    def __repr__(self) -> str:
        return f"{type(self).__name__}(nom={self._nom!r}, jeton={self._jeton!r})"


class JoueurHumain(Joueur):
    """La saisie est injectée : pas d'input() dans la logique du jeu."""

    def __init__(self, nom, jeton, saisie):
        super().__init__(nom, jeton)
        self._saisie = saisie

    def choisir_colonne(self, plateau, jeton_adverse):
        return self._saisie(plateau)


class JoueurIA(Joueur):
    """Délègue le choix à sa stratégie."""

    def __init__(self, nom, jeton, strategie):
        super().__init__(nom, jeton)
        self._strategie = strategie

    def choisir_colonne(self, plateau, jeton_adverse):
        return self._strategie.choisir(plateau, self.jeton, jeton_adverse)