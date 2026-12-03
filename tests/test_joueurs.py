import pytest
from puissance4.joueurs import Joueur, JoueurHumain, JoueurIA
from puissance4.plateau import Plateau


class FausseStrategie:                  # un « faux » (jour 3)
    def __init__(self, colonne):
        self.colonne = colonne
        self.appels = []

    def choisir(self, plateau, mon_jeton, jeton_adverse):
        self.appels.append((mon_jeton, jeton_adverse))
        return self.colonne


def test_joueur_est_abstrait():
    with pytest.raises(TypeError):
        Joueur("Personne", "X")


def test_nom_vide_refuse():
    with pytest.raises(ValueError):
        JoueurHumain("", "X", saisie=lambda p: 0)


def test_humain_utilise_sa_saisie():
    joueur = JoueurHumain("Aya", "X", saisie=lambda p: 4)
    assert joueur.choisir_colonne(Plateau(), "O") == 4


def test_ia_delegue_a_sa_strategie():
    strategie = FausseStrategie(2)
    ia = JoueurIA("Robot", "O", strategie)
    assert ia.choisir_colonne(Plateau(), "X") == 2
    assert strategie.appels == [("O", "X")]