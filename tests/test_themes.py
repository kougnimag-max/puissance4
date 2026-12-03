import pytest
from puissance4.plateau import Plateau
from puissance4.themes import (FabriqueTheme, ThemeClassique, ThemeCouleur,
                               THEMES, dessiner_plateau)


def test_fabrique_theme_est_abstraite():
    with pytest.raises(TypeError):
        FabriqueTheme()


def test_classique_plateau_vide():
    attendu = (" 1 2 3 4\n"
               "|. . . .|\n"
               "|. . . .|\n"
               "|. . . .|\n"
               "|. . . .|\n"
               "+-------+")
    assert dessiner_plateau(Plateau(4, 4), ThemeClassique()) == attendu


def test_classique_affiche_les_jetons():
    p = Plateau(4, 4)
    p.poser(0, "X")
    p.poser(1, "O")
    assert dessiner_plateau(p, ThemeClassique()).splitlines()[-2] == "|X O . .|"


def test_couleur_utilise_ses_propres_symboles():
    p = Plateau()
    p.poser(0, "O")
    dessin = dessiner_plateau(p, ThemeCouleur())
    assert "🟡" in dessin
    assert "🔴" not in dessin
    assert "." not in dessin          # rien du thème classique ne se mélange


@pytest.mark.parametrize("nom", sorted(THEMES))
def test_chaque_theme_dessine_toute_la_grille(nom):
    p = Plateau()
    p.poser(3, "X")
    p.poser(3, "O")
    lignes = dessiner_plateau(p, THEMES[nom]()).splitlines()
    assert len(lignes) == p.lignes + 2    # entête + grille + bordure


def test_message_classique():
    assert ThemeClassique().creer_message("Aya gagne !") == ">> Aya gagne !"