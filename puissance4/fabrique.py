"""Une seule porte d'entrée pour créer un joueur à partir d'un nom de type."""
import random

from puissance4.joueurs import JoueurHumain, JoueurIA
from puissance4.strategies import StrategieAleatoire, StrategieBloqueuse

_RECETTES = {}


def enregistrer(type_joueur):
    """Décorateur : ajoute une recette au registre."""
    def decorer(fonction):
        _RECETTES[type_joueur] = fonction
        return fonction
    return decorer


@enregistrer("humain")
def _humain(nom, jeton, saisie, rng):
    if saisie is None:
        raise ValueError("Un joueur humain a besoin d'une fonction de saisie")
    return JoueurHumain(nom, jeton, saisie)


@enregistrer("ia-facile")
def _ia_facile(nom, jeton, saisie, rng):
    return JoueurIA(nom, jeton, StrategieAleatoire(rng))


@enregistrer("ia-difficile")
def _ia_difficile(nom, jeton, saisie, rng):
    return JoueurIA(nom, jeton, StrategieBloqueuse(rng))


def creer_joueur(type_joueur, nom, jeton, saisie=None, rng=random):
    if type_joueur not in _RECETTES:
        raise ValueError(f"Type de joueur inconnu : {type_joueur}")
    return _RECETTES[type_joueur](nom, jeton, saisie, rng)


def types_disponibles() -> list[str]:
    return sorted(_RECETTES)