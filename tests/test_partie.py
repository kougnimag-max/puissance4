import pytest
from puissance4.fabrique import creer_joueur
from puissance4.partie import Partie
from puissance4.plateau import Plateau


def humain(nom, jeton, colonne=0):
    return creer_joueur("humain", nom, jeton, saisie=lambda p: colonne)


@pytest.fixture
def partie():
    return Partie(humain("Aya", "X"), humain("Bob", "O"))


def jouer_plusieurs(partie, colonnes):
    for colonne in colonnes:
        partie.jouer(colonne)


def test_x_commence_puis_alternance(partie):
    assert partie.joueur_courant.nom == "Aya"
    partie.jouer(0)
    assert partie.joueur_courant.nom == "Bob"
    partie.jouer(1)
    assert partie.joueur_courant.nom == "Aya"


def test_victoire_detectee(partie):
    jouer_plusieurs(partie, [0, 0, 1, 1, 2, 2, 3])   # X aligne la ligne du bas
    assert partie.gagnant.nom == "Aya"
    assert partie.est_terminee


def test_jouer_apres_la_fin_refuse(partie):
    jouer_plusieurs(partie, [0, 0, 1, 1, 2, 2, 3])
    with pytest.raises(RuntimeError):
        partie.jouer(4)


def test_annuler_rend_la_main_et_efface_la_victoire(partie):
    jouer_plusieurs(partie, [0, 0, 1, 1, 2, 2, 3])
    assert partie.annuler() is True
    assert partie.gagnant is None
    assert not partie.est_terminee
    assert partie.joueur_courant.nom == "Aya"
    assert partie.plateau.case(5, 3) is None


def test_jetons_identiques_refuses():
    with pytest.raises(ValueError):
        Partie(humain("A", "X"), humain("B", "X"))


def test_jouer_tour_demande_au_joueur():
    p = Partie(humain("Aya", "X", colonne=5), humain("Bob", "O"))
    assert p.jouer_tour() == 5
    assert p.plateau.case(5, 5) == "X"


def test_match_nul_quand_le_plateau_est_plein():
    plein = Plateau(4, 4)                # plateau injecté (jour 3)
    for c in range(4):
        for l in range(4):
            plein.poser(c, "AB"[(c + l) % 2])
    p = Partie(humain("Aya", "X"), humain("Bob", "O"), plateau=plein)
    assert p.est_terminee
    assert p.gagnant is None

def test_annuler_dernier_tour_revient_au_meme_joueur(partie):
        jouer_plusieurs(partie, [0, 1])  # Aya puis Bob
        assert partie.annuler_dernier_tour() is True
        assert partie.joueur_courant.nom == "Aya"
        assert partie.plateau.case(5, 0) is None
        assert partie.plateau.case(5, 1) is None

def test_annuler_dernier_tour_sans_coup(partie):
        assert partie.annuler_dernier_tour() is False