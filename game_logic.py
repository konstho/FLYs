import game_state as data
from sql_connection import connection


def get_random_airport(game_state_id):
    """Gets random airport from flight_game database"""
    airport_query = (
        "SELECT ident FROM airport WHERE type = 'large_airport' AND ident NOT IN (SELECT airport_ident FROM selected_airports where game_state_id = %s) ORDER BY RAND() LIMIT 1",
        (game_state_id,),
    )
    cursor = connection.cursor(buffered=True)
    cursor.execute(airport_query)
    airport = cursor.fetchone()
    return airport[0] if airport else None


def get_airport_name(airport):
    """Fetches airports name from database using ident"""
    cursor = connection.cursor(buffered=True)
    cursor.execute("SELECT name FROM airport where ident = %s", (airport,))
    airport_name = cursor.fetchone()
    return airport_name[0] if airport_name else None


# def set_selected(airport_name):
#     """Prevents the same airport from being chosen twice"""
#     update_query = f""
#     cursor = connection.cursor()
#     cursor.execute(update_query)


# def reset_selected():
#     """Resets already chosen airports"""
#     reset = f"update airport set selected = false"
#     cursor = connection.cursor(buffered=True)
#     cursor.execute(reset)


def get_airport_country(airport_name):
    """Gets country name for a chosen airport from the database"""
    country_query = f"SELECT country.name FROM country, airport WHERE airport.iso_country = country.iso_country AND airport.name = '{airport_name}'"
    cursor = connection.cursor(buffered=True)
    cursor.execute(country_query)
    country = cursor.fetchone()
    return country[0] if country else None


def get_continent_hint(airport_name):
    """Provides continent hint"""
    hint_query = f"SELECT continent FROM airport WHERE name = '{airport_name}'"
    cursor = connection.cursor(buffered=True)
    cursor.execute(hint_query)
    hint = cursor.fetchone()
    return hint[0] if hint else None


def get_municipality_hint(airport_name):
    """Provides municipality hint"""
    hint_query = f"SELECT municipality FROM airport WHERE name = '{airport_name}'"
    cursor = connection.cursor(buffered=True)
    cursor.execute(hint_query)
    hint = cursor.fetchone()
    return hint[0] if hint else None


def insert_into_leaderboard(userid, score):
    """Inserts score from played game into leaderboard"""
    cursor = connection.cursor(buffered=True)
    cursor.execute(
        "INSERT INTO leaderboard (userid, name, score) VALUES (%s, %s)",
        (userid, score),
    )
    leaderboard = cursor.fetchall()
    for row in leaderboard:
        print(row)


def get_leaderboard():
    """Get leaderboard information"""
    leaderboard_query = "SELECT distinct userid, name, score, RANK() OVER(ORDER BY score DESC) AS ranking from leaderboard, user where name is (select username from user where id = userid)"
    cursor = connection.cursor(buffered=True)
    cursor.execute(leaderboard_query)
    result = cursor.fetchall()
    return result if result else None


def playgame(userid, game_state_id):
    """Starts the game"""

    (
        score,
        total_incorrect,
        current_incorrect,
        airport_ident,
    ) = data.get_existing_gamestate(userid)

    if airport_ident is not None:
        airport = airport_ident
    else:
        airport = get_random_airport(game_state_id)
        data.insert_into_selected_airports(airport, game_state_id)

    airport_name = get_airport_name(airport)

    while score != 439:
        print("")
        print(f"Airport: {score + 1 } / 439\n")
        print(f"What country is this airport located in: {airport_name}")
        print(f"To exit and save your game, type 'quit'.\n")
        country_name = str.casefold(get_airport_country(airport_name))
        print(country_name)
        user_input = input("Input your guess: ").casefold()

        if user_input == "quit":
            data.update_gamestate(
                score,
                total_incorrect,
                current_incorrect,
                airport,
                userid,
            )
            insert_into_leaderboard(userid, score)
            print("Thank you for playing!")
            break

        if user_input != country_name:
            print("\nYour guess was wrong! Try again. \n")
            current_incorrect += 1
            total_incorrect += 1

            if current_incorrect == 1:
                print(
                    f"Here is your first hint! This country is located in {get_continent_hint(airport_name)}\n"
                )

            if current_incorrect == 2:
                print(
                    f"Here is your second hint! This airport is located in {get_municipality_hint(airport_name)}\n"
                )

            if current_incorrect == 3:
                print("You've used up all your hints.\n")

            if current_incorrect > 2:
                print(f"Continent: {get_continent_hint(airport_name)}")
                print(f"City: {get_municipality_hint(airport_name)}\n")

        else:
            print("Correct!")
            score += 1
            current_incorrect = 0
            airport = get_random_airport(game_state_id)
            airport_name = get_airport_name(airport)
            data.insert_into_selected_airports(airport, game_state_id)

    if score == 439:
        print("Congratulations! You beat the game!")
