"""Le plateau de Puissance 4 : uniquement la logique, aucun affichage."""

VIDE = None
ALIGNEMENT_GAGNANT = 4
# (pas en ligne, pas en colonne) : horizontale, verticale, diagonale ↘, diagonale ↙
DIRECTIONS = ((0, 1), (1, 0), (1, 1), (1, -1))


class Plateau:
    """Une grille de jetons. La ligne 0 est en haut, les jetons tombent vers le bas."""

    def __init__(self, lignes: int = 6, colonnes: int = 7):
        if lignes < ALIGNEMENT_GAGNANT or colonnes < ALIGNEMENT_GAGNANT:
            raise ValueError("Plateau trop petit pour aligner 4 jetons")
        self._lignes = lignes
        self._colonnes = colonnes
        self._grille = [[VIDE] * colonnes for _ in range(lignes)]

    @property
    def lignes(self) -> int:
        return self._lignes

    @property
    def colonnes(self) -> int:
        return self._colonnes

    def case(self, ligne: int, colonne: int):
        """Lecture d'une case (pour l'affichage)."""
        return self._grille[ligne][colonne]

    def colonne_pleine(self, colonne: int) -> bool:
        self._verifier_colonne(colonne)
        return self._grille[0][colonne] is not VIDE

    def colonnes_jouables(self) -> list[int]:
        return [c for c in range(self._colonnes) if not self.colonne_pleine(c)]

    def est_plein(self) -> bool:
        return not self.colonnes_jouables()

    def poser(self, colonne: int, jeton: str) -> int:
        """Fait tomber le jeton dans la colonne et renvoie la ligne où il s'arrête."""
        if jeton is VIDE:
            raise ValueError("Un jeton ne peut pas être vide")
        if self.colonne_pleine(colonne):
            raise ValueError(f"Colonne pleine : {colonne}")
        for ligne in reversed(range(self._lignes)):
            if self._grille[ligne][colonne] is VIDE:
                self._grille[ligne][colonne] = jeton
                return ligne

    def retirer(self, colonne: int) -> str:
        """Retire le jeton du haut de la colonne et le renvoie (utile pour annuler)."""
        self._verifier_colonne(colonne)
        for ligne in range(self._lignes):
            jeton = self._grille[ligne][colonne]
            if jeton is not VIDE:
                self._grille[ligne][colonne] = VIDE
                return jeton
        raise ValueError(f"Colonne vide : {colonne}")

    def aligne_quatre(self, jeton: str) -> bool:
        return any(
            self._aligne_depuis(ligne, colonne, dl, dc, jeton)
            for ligne in range(self._lignes)
            for colonne in range(self._colonnes)
            for dl, dc in DIRECTIONS
        )

    def _aligne_depuis(self, ligne, colonne, dl, dc, jeton) -> bool:
        for i in range(ALIGNEMENT_GAGNANT):
            l, c = ligne + i * dl, colonne + i * dc
            if not (0 <= l < self._lignes and 0 <= c < self._colonnes):
                return False
            if self._grille[l][c] != jeton:
                return False
        return True

    def _verifier_colonne(self, colonne: int) -> None:
        if not 0 <= colonne < self._colonnes:
            raise ValueError(f"Colonne invalide : {colonne}")

    def __repr__(self) -> str:
        return f"Plateau(lignes={self._lignes}, colonnes={self._colonnes})"