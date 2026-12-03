"""Chaque coup est un objet : on peut l'exécuter… et l'annuler."""
from typing import Protocol


class Commande(Protocol):
    def executer(self) -> None: ...
    def annuler(self) -> None: ...


class CoupCommande:
    def __init__(self, plateau, colonne: int, jeton: str):
        self._plateau = plateau
        self._colonne = colonne
        self._jeton = jeton
        self._ligne = None              # None = pas encore joué

    @property
    def colonne(self) -> int:
        return self._colonne

    def executer(self) -> None:
        if self._ligne is not None:
            raise RuntimeError("Ce coup a déjà été joué")
        self._ligne = self._plateau.poser(self._colonne, self._jeton)

    def annuler(self) -> None:
        if self._ligne is None:
            raise RuntimeError("Ce coup n'a pas été joué")
        self._plateau.retirer(self._colonne)
        self._ligne = None


class Historique:
    """Une pile de commandes : la dernière jouée est la première annulée."""

    def __init__(self):
        self._pile = []

    def executer(self, commande: Commande) -> None:
        commande.executer()             # si le coup est invalide, l'erreur part ici…
        self._pile.append(commande)     # …et il n'entre jamais dans l'historique

    def annuler(self) -> bool:
        if not self._pile:
            return False
        self._pile.pop().annuler()
        return True

    def __len__(self) -> int:
        return len(self._pile)