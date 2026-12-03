import pytest
from puissance4.plateau import Plateau


@pytest.fixture
def plateau():
    return Plateau()


def remplir(plateau, coups):
    """coups = liste de (colonne, jeton), joués dans l'ordre."""
    for colonne, jeton in coups:
        plateau.poser(colonne, jeton)


def test_le_jeton_tombe_en_bas(plateau):
    assert plateau.poser(3, "X") == 5
    assert plateau.case(5, 3) == "X"


def test_les_jetons_s_empilent(plateau):
    plateau.poser(3, "X")
    assert plateau.poser(3, "O") == 4


@pytest.mark.parametrize("colonne", [-1, 7, 100])
def test_colonne_invalide_refusee(plateau, colonne):
    with pytest.raises(ValueError):
        plateau.poser(colonne, "X")


def test_colonne_pleine_refusee(plateau):
    for _ in range(6):
        plateau.poser(0, "X")
    assert plateau.colonne_pleine(0)
    assert 0 not in plateau.colonnes_jouables()
    with pytest.raises(ValueError):
        plateau.poser(0, "O")


def test_retirer_annule_le_dernier_jeton(plateau):
    plateau.poser(2, "X")
    plateau.poser(2, "O")
    assert plateau.retirer(2) == "O"
    assert plateau.case(4, 2) is None
    assert plateau.case(5, 2) == "X"


def test_retirer_une_colonne_vide_est_refuse(plateau):
    with pytest.raises(ValueError):
        plateau.retirer(0)


def test_victoire_horizontale(plateau):
    remplir(plateau, [(0, "X"), (1, "X"), (2, "X"), (3, "X")])
    assert plateau.aligne_quatre("X")
    assert not plateau.aligne_quatre("O")


def test_victoire_verticale(plateau):
    remplir(plateau, [(4, "O")] * 4)
    assert plateau.aligne_quatre("O")


def test_victoire_diagonale_montante(plateau):
    remplir(plateau, [
        (0, "X"),
        (1, "O"), (1, "X"),
        (2, "O"), (2, "O"), (2, "X"),
        (3, "O"), (3, "O"), (3, "O"), (3, "X"),
    ])
    assert plateau.aligne_quatre("X")


def test_victoire_diagonale_descendante(plateau):
    remplir(plateau, [
        (3, "X"),
        (2, "O"), (2, "X"),
        (1, "O"), (1, "O"), (1, "X"),
        (0, "O"), (0, "O"), (0, "O"), (0, "X"),
    ])
    assert plateau.aligne_quatre("X")


def test_trois_alignes_ne_gagnent_pas(plateau):
    remplir(plateau, [(0, "X"), (1, "X"), (2, "X")])
    assert not plateau.aligne_quatre("X")


def test_plateau_plein(plateau):
    jetons = ["X", "O"]
    for colonne in range(7):
        for i in range(6):
            plateau.poser(colonne, jetons[(colonne + i) % 2])
    assert plateau.est_plein()