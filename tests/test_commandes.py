import pytest
from puissance4.commandes import CoupCommande, Historique
from puissance4.plateau import Plateau


def test_executer_pose_le_jeton():
    p = Plateau()
    CoupCommande(p, 3, "X").executer()
    assert p.case(5, 3) == "X"


def test_annuler_retire_le_jeton():
    p = Plateau()
    coup = CoupCommande(p, 3, "X")
    coup.executer()
    coup.annuler()
    assert p.case(5, 3) is None


def test_executer_deux_fois_refuse():
    coup = CoupCommande(Plateau(), 0, "X")
    coup.executer()
    with pytest.raises(RuntimeError):
        coup.executer()


def test_annuler_avant_executer_refuse():
    with pytest.raises(RuntimeError):
        CoupCommande(Plateau(), 0, "X").annuler()


def test_historique_annule_dans_l_ordre_inverse():
    p = Plateau()
    h = Historique()
    h.executer(CoupCommande(p, 0, "X"))
    h.executer(CoupCommande(p, 1, "O"))
    h.annuler()
    assert p.case(5, 1) is None
    assert p.case(5, 0) == "X"
    assert len(h) == 1


def test_historique_vide_annuler_renvoie_false():
    assert Historique().annuler() is False


def test_coup_invalide_pas_dans_historique():
    h = Historique()
    with pytest.raises(ValueError):
        h.executer(CoupCommande(Plateau(), 99, "X"))
    assert len(h) == 0