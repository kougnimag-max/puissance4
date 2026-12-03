"""Abstract Factory : chaque thème fabrique une famille d'éléments d'affichage assortis."""
from abc import ABC, abstractmethod


class FabriqueTheme(ABC):
    @abstractmethod
    def creer_jeton(self, jeton) -> str:
        """Le symbole affiché pour "X", "O" ou une case vide (None)."""

    @abstractmethod
    def creer_entete(self, colonnes: int) -> str:
        """La ligne des numéros de colonnes."""

    @abstractmethod
    def creer_bordure(self, colonnes: int) -> str:
        """Le bas du plateau."""

    @abstractmethod
    def creer_message(self, texte: str) -> str:
        """Un message mis en forme dans le style du thème."""


class ThemeClassique(FabriqueTheme):
    SYMBOLES = {"X": "X", "O": "O", None: "."}

    def creer_jeton(self, jeton):
        return self.SYMBOLES[jeton]

    def creer_entete(self, colonnes):
        return " " + " ".join(str(c + 1) for c in range(colonnes))

    def creer_bordure(self, colonnes):
        return "+" + "-" * (2 * colonnes - 1) + "+"

    def creer_message(self, texte):
        return f">> {texte}"


class ThemeCouleur(FabriqueTheme):
    SYMBOLES = {"X": "🔴", "O": "🟡", None: "⚪"}

    def creer_jeton(self, jeton):
        return self.SYMBOLES[jeton]

    def creer_entete(self, colonnes):
        return " " + "  ".join(str(c + 1) for c in range(colonnes))

    def creer_bordure(self, colonnes):
        return "+" + "-" * (3 * colonnes - 1) + "+"

    def creer_message(self, texte):
        return f"★ {texte} ★"


THEMES = {"classique": ThemeClassique, "couleur": ThemeCouleur}


def dessiner_plateau(plateau, theme: FabriqueTheme) -> str:
    """Le client : il ne connaît que l'interface FabriqueTheme, et ne contient aucun if."""
    lignes = [theme.creer_entete(plateau.colonnes)]
    for l in range(plateau.lignes):
        cases = (theme.creer_jeton(plateau.case(l, c)) for c in range(plateau.colonnes))
        lignes.append("|" + " ".join(cases) + "|")
    lignes.append(theme.creer_bordure(plateau.colonnes))
    return "\n".join(lignes)