import pytest
from puissance4.fabrique import creer_joueur, types_disponibles
from puissance4.joueurs import JoueurHumain, JoueurIA


def test_types_disponibles():
    assert types_disponibles() == ["humain", "ia-difficile", "ia-facile"]


@pytest.mark.parametrize("type_joueur", ["ia-facile", "ia-difficile"])
def test_creer_une_ia(type_joueur):
    joueur = creer_joueur(type_joueur, "Robot", "O")
    assert isinstance(joueur, JoueurIA)
    assert joueur.jeton == "O"


def test_creer_un_humain():
    joueur = creer_joueur("humain", "Aya", "X", saisie=lambda p: 0)
    assert isinstance(joueur, JoueurHumain)


def test_humain_sans_saisie_refuse():
    with pytest.raises(ValueError):
        creer_joueur("humain", "Aya", "X")


def test_type_inconnu_refuse():
    with pytest.raises(ValueError):
        creer_joueur("dragon", "X", "X")