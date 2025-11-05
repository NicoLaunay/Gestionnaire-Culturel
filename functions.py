import csv
import os

HEADERS = ["title", "genre", "pc", "ps", "xbox", "nintendo", "year", "played"]

def save_csv(data: dict):
    with open("games.csv", "w", encoding='utf-8', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=HEADERS)
        writer.writeheader()
        writer.writerows(data)


def create_csv():
    """
    Creates an empty csv with headers
    """
    if input("Etes-vous sûr de vouloir réinitialiser la base de données ?: ").lower() == "oui":
        headers = ["title", "genre", "pc", "ps", "xbox", "nintendo", "year", "played"]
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

    name = input("Titre du jeu: ").lower() or "-"
    genre = input("Genre du jeu: ").lower() or "-"
    year = input("Année de sortie du jeu: ")
    pc = "yes" if input("Le jeu est-il disponible sur PC ? (oui/NON): ") == "oui" else "no"
    ps = "yes" if input("Le jeu est-il disponible sur Playstation ? (oui/NON): ") == "oui" else "no"
    xbox = "yes" if input("Le jeu est-il disponible sur Xbox ? (oui/NON): ") == "oui" else "no"
    nintendo = "yes" if input("Le jeu est-il disponible sur console Nintendo ? (oui/NON): ") == "oui" else "no"
    played = "yes" if input("Avez-vous joué à ce jeu ? (oui/NON): ") == "oui" else "no"

    if year and year.isdigit():     # Controls if year input is actually a number
        year = int(year)
    else:
        year = 0

    with open(path, "a", encoding='utf-8', newline='') as file:
        file.write(f"{name},{genre},{pc},{ps},{xbox},{nintendo},{year},{played}\n")

    input(f"""Le  jeu {name.upper()} a bien été ajouté.
ENTREE pour continuer""")


def game_stringify(game: dict) -> str:
    """
    Returns the details of a single game formatted for print
    """
    return f"""
- {game['title'].upper()} -
Genre : {game['genre'].capitalize()}
Année : {game["year"]}
Disponible sur :{" PC" if (game["pc"]=="yes") else ""}{" Playstation" if (game["ps"]=="yes") else ""}{" Xbox" if (game["xbox"]=="yes") else ""}{" Nintendo" if (game["nintendo"]=="yes") else ""}
Joué : {"Oui" if (game["played"]=="yes") else "Non"}"""


def print_games(path: str):
    """
    Reads csv and returns the game list with details formatted for print
    """
    os.system('cls')

    for row in import_csv(path):
        print(game_stringify(row))


def search_game(path: str) -> str:
    """
    Searches for a game (ignores case)
    """
    os.system('cls')
    search = input("Quel jeu recherchez-vous ? : ")

    output = ''
    for row in import_csv(path):
        if search.lower() in row["title"].lower():
            output = output + "\n" + game_stringify(row)
    return (output if output else "Désolé ce jeu n'est pas encore enregistré.")


def delete_game(path: str):
    """
    Asks and deletes an entry from the csv
    """
    os.system('cls')
    search = input("Quel jeu voulez-vous supprimer ? : ")

    data = import_csv(path)
    new_data = []

    for row in data:
        if row["title"].lower() != search.lower():
            new_data.append(row)

    save_csv(new_data)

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
    new_data = []

    for row in data:
        if row["title"].lower() == search.lower():
            (status, new_status, new_played) = ("joué", "non joué", "no") if row["played"]=="yes" else ("non joué", "joué", "yes")

            new_val = input(f"Ce jeu est actuellement noté comme {status}, voulez vous le noter comme {new_status} ? : ")
            if new_val == "oui":
                row["played"] = new_played
                input(f"""Le statut du jeu {search.upper()} a bien été modifié.
ENTREE pour continuer""")
        new_data.append(row)

    save_csv(new_data)
        

def count_games(path: str) -> str:
    """
    Counts the total number of games
    """
    os.system('cls')
    nb_jeux = len(import_csv(path))

    return f"Il y a {nb_jeux} jeu{"x" if nb_jeux > 1 else ""} d'enregistré{"s" if nb_jeux > 1 else ""}."

def count_played(path: str) -> str:
    """
    Counts the numer of played/unplayed games
    """
    os.system('cls')
    data = import_csv(path)

    nb_played = 0 
    for game in data:
        nb_played = (nb_played + 1) if game["played"] == "yes" else nb_played
    
    return f"""Jeux joués : {nb_played}
Jeux non joués : {len(data) - nb_played}"""


def filter_games(path: str, filter: str) -> str:
    """
    Filters games corresponding to a choice of parameters
    """
    os.system('cls')

    # Selecting the type of filter
    list_values = []
    match filter:
        
        case "genre":
            end = False
            while not end:
                list_values.append(input("Ajouter un genre à la recherche (ou ENTREE pour valider) : ").lower() or "")
                end = False if (list_values[-1]) else True
            list_values.pop()

        case "year":
            min = int(input("A partir de quelle année ? : "))
            max = int(input("Jusqu'à quelle année ? : "))
            list_values = [str(x) for x in range(min, max+1)]

        case "platform":
            filter = input("Entrez une plateforme (pc, ps, xbox, nintendo) : ").lower()
            list_values = ["yes"]
        
        case _:
            input(f"""Désolé, commande invalide.
ENTREE pour continuer""")

    # Filtering games
    data = import_csv(path)
    games_filtered = []

    for game in data:
        i = 0
        while (game not in games_filtered) and (i < len(list_values)):
            if list_values[i] in game[filter]:
                games_filtered.append(game)
            i += 1

    output = ''
    for game in games_filtered:
        output = output + game_stringify(game)
    
    return output