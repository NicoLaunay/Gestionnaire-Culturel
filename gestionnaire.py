import os
from functions import *

DATABASE = "games.csv"

def stats_menu(database: str):
    """
    Shows stats menu and redirects to functions
    """
    while True:
        os.system('cls')

        print("""Voulez-vous :
- Nb. jeux total            [1]
- Nb. jeux joués/non joués  [2]
- RETOUR                    [x]""")
        match input():
            case "1":
                print(count_games(database))
                input('ENTREE pour retourner au menu')
            case "2":
                print(count_played(database))
                input('ENTREE pour retourner au menu')
            case "x":
                break
            case _:
                input("""Désolé, commande invalide
ENTREE pour continuer""")


def options_menu(database: str):
    """
    Shows options menu and redirects to functions
    """
    while True:
        os.system('cls')

        print("""Voulez-vous :
- réinitialiser database    [1]
- RETOUR                    [x]""")
        match input():
            case "1":
                create_csv()
            case "x":
                break
            case _:
                input("""Désolé, commande invalide
ENTREE pour continuer""")


def menu(database: str):
    """
    Shows main menu and redirects to functions
    """
    while True:
        os.system('cls')

        print("""Voulez-vous :
- Ajouter un jeu             [1]
- Afficher la liste des jeux [2]
- Rechercher un jeu          [3]
- Supprimer un jeu           [4]
- Changer le statut d'un jeu [5]
- STATISTIQUES               [6]
- OPTIONS                    [c]
- QUITTER                    [x]""")
        match input():
            case "1":
                add_game(database)
            case "2":
                print(print_games(database))
                input('ENTREE pour retourner au menu')
            case "3":
                print(search_game(database))
                input('ENTREE pour retourner au menu')
            case "4":
                delete_game(database)
            case "5":
                mark_as_played(database)
            case "6":
                stats_menu(database)
            case "c":
                options_menu(database)
            case "x":
                break
            case _:
                input("""Désolé, commande invalide
ENTREE pour continuer""")
            
menu(DATABASE)