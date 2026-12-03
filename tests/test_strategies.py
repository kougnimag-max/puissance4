from puissance4.plateau import Plateau
from puissance4.strategies import StrategieAleatoire, StrategieBloqueuse


def remplir(plateau, coups):
    for colonne, jeton in coups:
        plateau.poser(colonne, jeton)


def photo(plateau):
    return [[plateau.case(l, c) for c in range(plateau.colonnes)]
            for l in range(plateau.lignes)]


def test_aleatoire_ne_joue_que_les_colonnes_libres():
    p = Plateau()
    for colonne in range(6):            # colonnes 0 à 5 pleines
        for i in range(6):
            p.poser(colonne, "XO"[(colonne + i) % 2])
    assert StrategieAleatoire().choisir(p, "X", "O") == 6


def test_bloqueuse_gagne_quand_elle_peut():
    p = Plateau()
    remplir(p, [(0, "X"), (1, "X"), (2, "X")])
    assert StrategieBloqueuse().choisir(p, "X", "O") == 3


def test_bloqueuse_bloque_l_adversaire():
    p = Plateau()
    remplir(p, [(0, "O"), (1, "O"), (2, "O")])
    assert StrategieBloqueuse().choisir(p, "X", "O") == 3


def test_gagner_passe_avant_bloquer():
    p = Plateau()
    remplir(p, [(0, "O"), (1, "O"), (2, "O"),
                (6, "X"), (6, "X"), (6, "X")])
    assert StrategieBloqueuse().choisir(p, "X", "O") == 6


def test_bloqueuse_ne_modifie_pas_le_plateau():
    p = Plateau()
    remplir(p, [(0, "O"), (1, "O"), (3, "X")])
    avant = photo(p)
    StrategieBloqueuse().choisir(p, "X", "O")
    assert photo(p) == avant