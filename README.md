# Puissance 4 – POO & Design Patterns

Binôme :KOUGNIMA Godwin / GUETAPE Pierrette
Module :B2 · Conception POO & Design Patterns

Un Puissance 4 en ligne de commande, jouable à deux humains, contre une IA ou entre deux IA, avec annulation des coups et deux thèmes d'affichage.
Le jeu est un prétexte : l'objectif est la **qualité de la conception**. Le détail des choix est dans [RAPPORT.md](RAPPORT.md).

## Installation

Python 3.12 ou plus.

```
pip install -r requirements.txt
```

## Jouer

```
python -m puissance4.jeu
```

1. Choisis un thème, puis le type et le nom de chaque joueur (`humain`, `ia-facile`, `ia-difficile`).
2. À ton tour, tape un numéro de colonne de **1 à 7**, **a** pour annuler ton dernier tour, ou **q** pour abandonner.
3. Le premier qui aligne 4 jetons (horizontal, vertical ou diagonal) gagne.

## Tests

```
python -m pytest -q
```

52 tests, qui portent uniquement sur la logique du jeu (jamais sur l'affichage).

## Design patterns

| Pattern | Famille | Où | Pourquoi (en une phrase) |
|---|---|---|---|
| Fabrique simple + registre | Création | `fabrique.py` | Créer le bon joueur à partir d'un nom de type, sans `if` ; ajouter un type = une fonction décorée. |
| Abstract Factory | Création | `themes.py` | Garantir que jetons, entête, bordure et messages d'un thème vont toujours ensemble. |
| Facade | Structure | `partie.py` | L'interface ne pilote le moteur qu'à travers une seule classe, `Partie`. |
| Strategy | Comportement | `strategies.py` | Des niveaux d'IA interchangeables, choisis de l'extérieur, sans `if niveau == …`. |
| Command | Comportement | `commandes.py` | Chaque coup est un objet qui sait s'exécuter et s'annuler, empilé dans un historique. |

## Diagramme de classes

```mermaid
classDiagram
    class Partie {
        <<facade>>
        -_plateau: Plateau
        -_joueurs: tuple
        -_historique: Historique
        -_gagnant: Joueur
        +joueur_courant: Joueur
        +est_terminee: bool
        +jouer(colonne)
        +jouer_tour() int
        +annuler() bool
        +annuler_dernier_tour() bool
    }
    class Plateau {
        -_grille: list
        +lignes: int
        +colonnes: int
        +poser(colonne, jeton) int
        +retirer(colonne) str
        +colonnes_jouables() list
        +aligne_quatre(jeton) bool
        +est_plein() bool
    }
    class Joueur {
        <<abstract>>
        +nom: str
        +jeton: str
        +choisir_colonne(plateau, jeton_adverse)* int
    }
    class JoueurHumain {
        -_saisie
    }
    class JoueurIA {
        -_strategie: StrategieIA
    }
    class StrategieIA {
        <<protocol>>
        +choisir(plateau, mon_jeton, jeton_adverse) int
    }
    class StrategieAleatoire {
        -_rng
    }
    class StrategieBloqueuse {
        -_secours: StrategieAleatoire
    }
    class Commande {
        <<protocol>>
        +executer()
        +annuler()
    }
    class CoupCommande {
        -_colonne: int
        -_jeton: str
        -_ligne: int
    }
    class Historique {
        -_pile: list
        +executer(commande)
        +annuler() bool
    }
    class FabriqueTheme {
        <<abstract>>
        +creer_jeton(jeton)* str
        +creer_entete(colonnes)* str
        +creer_bordure(colonnes)* str
        +creer_message(texte)* str
    }
    class ThemeClassique
    class ThemeCouleur

    Partie *-- Plateau
    Partie o-- "2" Joueur
    Partie *-- Historique
    Joueur <|-- JoueurHumain
    Joueur <|-- JoueurIA
    JoueurIA o-- StrategieIA
    StrategieIA <|.. StrategieAleatoire
    StrategieIA <|.. StrategieBloqueuse
    StrategieBloqueuse *-- StrategieAleatoire
    Commande <|.. CoupCommande
    Historique o-- "0..*" Commande
    CoupCommande --> Plateau
    FabriqueTheme <|-- ThemeClassique
    FabriqueTheme <|-- ThemeCouleur
```

Les fonctions `creer_joueur()` (fabrique) et `dessiner_plateau()` (client des thèmes) ne sont pas des classes, elles ne figurent donc pas dans ce diagramme.

## Structure

```
puissance4/
├── puissance4/
│   ├── plateau.py      grille et règles
│   ├── joueurs.py      Joueur, JoueurHumain, JoueurIA
│   ├── strategies.py   Strategy : IA
│   ├── fabrique.py     fabrique + registre de joueurs
│   ├── commandes.py    Command : coups annulables
│   ├── partie.py       Facade
│   ├── themes.py       Abstract Factory : affichage
│   └── jeu.py          interface terminal
├── tests/              52 tests pytest
├── RAPPORT.md
└── requirements.txt
```