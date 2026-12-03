"""Façade : la seule classe que l'interface (terminal ou pygame) doit connaître."""
from puissance4.commandes import CoupCommande, Historique
from puissance4.plateau import Plateau


class Partie:
    def __init__(self, joueur1, joueur2, plateau=None, historique=None):
        if joueur1.jeton == joueur2.jeton:
            raise ValueError("Les deux joueurs doivent avoir des jetons différents")
        self._joueurs = (joueur1, joueur2)
        # « is None » et pas « or » : un Historique vide vaut False (il a un __len__)
        self._plateau = Plateau() if plateau is None else plateau
        self._historique = Historique() if historique is None else historique
        self._gagnant = None

    @property
    def plateau(self):
        return self._plateau

    @property
    def joueurs(self):
        return self._joueurs

    @property
    def joueur_courant(self):
        return self._joueurs[len(self._historique) % 2]

    @property
    def adversaire(self):
        return self._joueurs[(len(self._historique) + 1) % 2]

    @property
    def gagnant(self):
        return self._gagnant

    @property
    def est_terminee(self) -> bool:
        return self._gagnant is not None or self._plateau.est_plein()

    def jouer(self, colonne: int) -> None:
        if self.est_terminee:
            raise RuntimeError("La partie est terminée")
        joueur = self.joueur_courant
        self._historique.executer(CoupCommande(self._plateau, colonne, joueur.jeton))
        if self._plateau.aligne_quatre(joueur.jeton):
            self._gagnant = joueur

    def jouer_tour(self) -> int:
        """Demande au joueur courant (humain ou IA) de choisir, puis joue."""
        colonne = self.joueur_courant.choisir_colonne(self._plateau, self.adversaire.jeton)
        self.jouer(colonne)
        return colonne

    def annuler(self) -> bool:
        if not self._historique.annuler():
            return False
        self._gagnant = None
        return True

    def annuler_dernier_tour(self) -> bool:
        """Annule les coups jusqu'à ce que ce soit de nouveau au joueur courant de jouer."""
        demandeur = self.joueur_courant
        annule = False
        while self.annuler():
            annule = True
            if self.joueur_courant is demandeur:
                break
        return annule