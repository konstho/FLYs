import game_state as data
from sql_connection import connection


def get_random_airport(game_state_id):
    """Gets random airport from flight_game database"""
    airport_query = (
        f"SELECT ident FROM airport WHERE type = 'large_airport' AND ident NOT IN (SELECT airport_ident FROM selected_airports where game_state_id = '{game_state_id}') ORDER BY RAND() LIMIT 1"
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


def upsert_into_leaderboard(userid, score):
    """Inserts score from played game into leaderboard"""
    cursor = connection.cursor(buffered=True)
    cursor.execute(f"select username from user where id = '{userid}'")
    name = cursor.fetchone()
    cursor.execute(
        "INSERT INTO leaderboard (user_id, name, score) VALUES (%s, %s, %s) ON DUPLICATE KEY UPDATE score = %s",
        (userid, name[0], score, score),
    )


def get_leaderboard():
    """Get leaderboard information"""
    leaderboard_query = "SELECT distinct user_id, name, score, RANK() OVER(ORDER BY score DESC) AS ranking from leaderboard"
    cursor = connection.cursor(buffered=True)
    cursor.execute(leaderboard_query)
    leaderboard_data = cursor.fetchall()
    print("User ID   Username   Score   Rank")
    for row in leaderboard_data:
        print(f"{row[0]} {row[1]} {row[2]} {row[3]}")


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
        print(f"To save your game and exit to main menu, type 'quit'.\n")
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
            upsert_into_leaderboard(userid, score)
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
            print("Congratulations! You have won the game!")
