import csv
import os

def create_csv():
    """
    Creates an empty csv with headers
    """
    if input("Etes-vous sûr de vouloir réinitialiser la base de données ?: ").lower() == "oui":
        headers = ["title", "genre", "PC", "PS", "Xbox", "Nintendo", "year", "played"]
        with open("games.csv", "w", encoding='utf-8', newline='') as file:
            writer = csv.DictWriter(file, fieldnames=headers)
            writer.writeheader()
            # writer.writerow({})


def import_csv(path: str) -> list:
    """
    Returns a list of dictionaries containing the csv data
    """
    with open(path, "r", encoding='utf-8', newline='') as file:
        reader = csv.DictReader(file)
        output = list(reader)

    return output


def add_game(path: str):
    """
    Asks for details and adds a line to the file
    """
    os.system('cls')

    name = input("Titre du jeu: ")
    genre = input("Genre du jeu: ")
    year = input("Année de sortie du jeu: ")
    pc = "yes" if input("Le jeu est-il disponible sur PC ? (oui/non): ") == "oui" else "no"
    ps = "yes" if input("Le jeu est-il disponible sur Playstation ? (oui/non): ") == "oui" else "no"
    xbox = "yes" if input("Le jeu est-il disponible sur Xbox ? (oui/non): ") == "oui" else "no"
    nintendo = "yes" if input("Le jeu est-il disponible sur console Nintendo ? (oui/non): ") == "oui" else "no"
    played = "yes" if input("Avez-vous joué à ce jeu ? (oui/non): ") == "oui" else "no"

    with open(path, "a", encoding='utf-8', newline='') as file:
        file.write(f"{name},{genre},{pc},{ps},{xbox},{nintendo},{year},{played}\n")

    input(f"""Le  jeu {name.upper()} a bien été ajouté.
ENTREE pour continuer""")


def print_a_game(game: dict) -> str:
    """
    Returns the details of a single game formatted for print
    """
    return f"""
- {game['title'].upper()} -
Genre : {game['genre']}
Année : {game["year"]}
Disponible sur :{" PC" if (game["PC"]=="yes") else ""}{" Playstation" if (game["PS"]=="yes") else ""}{" Xbox" if (game["Xbox"]=="yes") else ""}{" Nintendo" if (game["Nintendo"]=="yes") else ""}
Joué : {"Oui" if (game["played"]=="yes") else "Non"}
"""


def print_games(path: str) -> str:
    """
    Reads csv and returns the game list with details formatted for print
    """
    os.system('cls')

    output = ""
    for row in import_csv(path):
        output = output + print_a_game(row)

    return output


def search_game(path: str) -> str:
    """
    Searches for a game (ignores case)
    """
    os.system('cls')
    search = input("Quel jeu recherchez-vous ? : ")

    for row in import_csv(path):
        if row["title"].lower() == search.lower():
            return print_a_game(row)
    return "Désolé ce jeu n'est pas encore enregistré."


def delete_game(path: str):
    """
    Asks and deletes an entry from the csv
    """
    os.system('cls')
    search = input("Quel jeu voulez-vous supprimer ? : ")

    data = import_csv(path)
    headers = data[0].keys()

    with open(path, "w", encoding='utf-8', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=headers)
        writer.writeheader()
        for row in data:
            if row["title"].lower() != search.lower():
                writer.writerow(row)
    input(f"""Le jeu {search.upper()} a bien été supprimé.
ENTREE pour continuer""")


def mark_as_played(path: str):
    """
    Modifies the "played" field to "yes"
    """
    os.system('cls')
    search = input("Quel jeu voulez-vous modifier ? : ")
    # new_val = input("Avez-vous joué à ce jeu ? (oui/non): ")

    data = import_csv(path)
    headers = data[0].keys()
    
    with open(path, "w", encoding='utf-8', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=headers)
        writer.writeheader()
        for row in data:
            if row["title"].lower() == search.lower():
                (status, new_status, new_played) = ("joué", "non joué", "no") if row["played"]=="yes" else ("non joué", "joué", "yes")

                new_val = input(f"Ce jeu est actuellement noté comme {status}, voulez vous le noter comme {new_status} ? : ")
                row["played"] = new_played if (new_val=="oui") else row["played"]

            writer.writerow(row)
        input(f"""Le statut du jeu {search.upper()} a bien été modifié.
ENTREE pour continuer""")
        

def count_games(path: str) -> str:
    os.system('cls')

    nb_jeux = len(import_csv(path))
    return f"Il y a {nb_jeux} jeu{"x" if nb_jeux > 1 else ""} d'enregistré{"s" if nb_jeux > 1 else ""}."

def count_played(path: str) -> str:
    os.system('cls')
    data = import_csv(path)

    nb_played = 0 
    for game in data:
        nb_played = (nb_played + 1) if game["played"] == "yes" else nb_played
    
    return f"""Jeux joués : {nb_played}
Jeux non joués : {len(data) - nb_played}"""