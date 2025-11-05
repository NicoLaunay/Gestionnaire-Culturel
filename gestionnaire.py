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
- Nb. par genres [inactif]  [3]
- FILTRER                   [4]
- RETOUR                    [x]""")
        match input():
            case "1":
                print(count_games(database))
                input('\nENTREE pour retourner au menu')
            case "2":
                print(count_played(database))
                input('\nENTREE pour retourner au menu')
            case "3":
                pass
                input('\nENTREE pour retourner au menu')
            case "4":
                filters_menu(database)
            case "x":
                break
            case _:
                input("""Désolé, commande invalide
ENTREE pour continuer""")


def filters_menu(database: str):
    """
    Shows stats menu and redirects to functions
    """
    while True:
        os.system('cls')

        print("""Filtrer par :
- Genres            [1]
- Années            [2]
- Plateforme        [3]
- RETOUR            [x]""")
        match input():
            case "1":
                print(filter_games(database, "genre"))
                input('\nENTREE pour retourner au menu')
            case "2":
                print(filter_games(database, "year"))
                input('\nENTREE pour retourner au menu')
            case "3":
                print(filter_games(database, "platform"))
                input('\nENTREE pour retourner au menu')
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
                print_games(database)
                input('\nENTREE pour retourner au menu')
            case "3":
                print(search_game(database))
                input('\nENTREE pour retourner au menu')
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