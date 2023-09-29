import mysql.connector

# Create a MySQL connection
connection = mysql.connector.connect(
    host="localhost",
    port=3306,
    database="flight_game",
    user="root",
    password="2311",
    autocommit=True
)


# Function to get a random airport from flight_game database
def airport():
    airport_query = "SELECT name FROM airport WHERE type = 'large_airport' ORDER BY RAND() LIMIT 1"
    cursor = connection.cursor()
    cursor.execute(airport_query)
    airport_name = cursor.fetchone()
    cursor.close()  # Close the cursor
    return airport_name[0] if airport_name else None


# Function to get country name for a given airport
def countryname(airport_name):
    country_query = f"SELECT country.name FROM country, airport WHERE airport.iso_country = country.iso_country AND airport.name = '{airport_name}'"
    cursor = connection.cursor()
    cursor.execute(country_query)
    country = cursor.fetchone()
    cursor.close()
    return country[0] if country else None


# Function to provide hint 1
def hint1(airport_name):
    hint_query = f"SELECT continent FROM airport WHERE name = '{airport_name}'"
    cursor = connection.cursor()
    cursor.execute(hint_query)
    hint = cursor.fetchone()
    cursor.close()
    return hint[0] if hint else None


# Function to provide hint 2
def hint2(airport_name):
    hint_query = f"SELECT municipality FROM airport WHERE name = '{airport_name}'"
    cursor = connection.cursor()
    cursor.execute(hint_query)
    hint = cursor.fetchone()
    cursor.close()
    return hint[0] if hint else None


# Function to get leaderboard information
def getleaderboard():
    leaderboard_query = "SELECT distinct name, score, RANK() OVER(ORDER BY score DESC) AS ranking from leaderboard;"
    cursor = connection.cursor()
    cursor.execute(leaderboard_query)
    result = cursor.fetchall()
    cursor.close()
    return result


# # Function to add a new user to the database
# def adduser(username, password):

def playgame():

    wrong = 0
    airport_num = 1
    score = 0
    incorrect_guesses = 0

    airport_name = airport()

    while score != 446:

        print(f"Airport: {airport_num} / 446")
        print(f"What country is this airport located in: {airport_name}")
        country_name = str.casefold(countryname(airport_name))
        print(country_name)
        guess = str.casefold(input("Input your guess: "))

        if guess != country_name:
            print("\nYour guess was wrong! Try again. \n")
            incorrect_guesses += 1
            wrong += 1

            if wrong == 1:
                print(f"Here is your first hint! This country is located in {hint1(airport_name)}\n")

            if wrong == 2:
                print(f"Here is your second hint! This airport is located in {hint2(airport_name)}\n")

            if wrong == 3:
                print("You've used up all your hints.\n")

            if wrong > 2:
                print(f"Continent: {hint1(airport_name)}")
                print(f"City: {hint2(airport_name)}\n")

        else:
            print("Correct!")
            score += 1
            airport_num =+ 1
            wrong = 0
            airport_name = airport()
