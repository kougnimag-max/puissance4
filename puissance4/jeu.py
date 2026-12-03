"""Interface terminal : elle ne pilote le jeu qu'à travers la façade Partie."""
from puissance4.fabrique import creer_joueur, types_disponibles
from puissance4.partie import Partie
from puissance4.themes import THEMES, dessiner_plateau


class Annulation(Exception):
    """Le joueur humain demande d'annuler son dernier tour."""


class Abandon(Exception):
    """Le joueur humain quitte la partie."""


def choisir(question, options):
    while True:
        print(question)
        for i, option in enumerate(options, start=1):
            print(f"  {i}. {option}")
        reponse = input("> ").strip()
        if reponse.isdigit() and 1 <= int(reponse) <= len(options):
            return options[int(reponse) - 1]
        print("Choix invalide.")


def saisie_clavier(plateau):
    """La fonction de saisie injectée dans les joueurs humains."""
    while True:
        reponse = input(f"Colonne (1-{plateau.colonnes}), a = annuler, q = quitter : ").strip().lower()
        if reponse == "a":
            raise Annulation
        if reponse == "q":
            raise Abandon
        if reponse.isdigit():
            colonne = int(reponse) - 1
            if colonne in plateau.colonnes_jouables():
                return colonne
        print("Coup impossible, réessaie.")


def configurer_joueur(numero, jeton):
    type_joueur = choisir(f"Joueur {numero} ({jeton}) :", types_disponibles())
    nom = input("Nom : ").strip() or f"Joueur {numero}"
    return creer_joueur(type_joueur, nom, jeton, saisie=saisie_clavier)


def jouer_partie(partie, theme):
    while not partie.est_terminee:
        print()
        print(dessiner_plateau(partie.plateau, theme))
        joueur = partie.joueur_courant
        print(theme.creer_message(f"Au tour de {joueur.nom} ({theme.creer_jeton(joueur.jeton)})"))
        try:
            colonne = partie.jouer_tour()
            print(f"{joueur.nom} joue en colonne {colonne + 1}")
        except Annulation:
            if not partie.annuler_dernier_tour():
                print("Rien à annuler.")
        except Abandon:
            print(theme.creer_message(f"{joueur.nom} abandonne."))
            return

    print()
    print(dessiner_plateau(partie.plateau, theme))
    resultat = f"{partie.gagnant.nom} gagne !" if partie.gagnant else "Match nul !"
    print(theme.creer_message(resultat))


def main():
    print("=== PUISSANCE 4 ===")
    theme = THEMES[choisir("Thème :", sorted(THEMES))]()
    joueur1 = configurer_joueur(1, "X")
    joueur2 = configurer_joueur(2, "O")
    while True:
        jouer_partie(Partie(joueur1, joueur2), theme)
        if input("Rejouer ? (o/n) ").strip().lower() != "o":
            print("À bientôt !")
            break


if __name__ == "__main__":
    main()