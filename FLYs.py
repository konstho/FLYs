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
    cursora = connection.cursor()
    cursora.execute(airport_query)
    airport_name = cursora.fetchone()
    cursora.close()  # Close the cursor
    return airport_name[0] if airport_name else None


# Function to get country name for a given airport
def countryname(airport_name):
    country_query = "SELECT country.name FROM country, airport WHERE airport.iso_country = country.iso_country AND airport.name = %s"
    cursorc = connection.cursor()
    cursorc.execute(country_query, (airport_name,))
    country = cursorc.fetchone()
    cursorc.close()  # Close the cursor
    return country[0] if country else None


# Function to provide hint 1
def hint1(airport_name):
    hint_query = f"SELECT continent FROM airport WHERE name = '{airport_name}'"
    cursorh1 = connection.cursor()
    cursorh1.execute(hint_query)
    hint = cursorh1.fetchone()
    return hint[0] if hint else None


# Function to provide hint 2
def hint2(airport_name):
    hint_query = f"SELECT municipality FROM airport WHERE name = '{airport_name}'"
    cursorh2 = connection.cursor()
    cursorh2.execute(hint_query)
    hint = cursorh2.fetchone()
    return hint[0] if hint else None


# Function to get leaderboard information
def getleaderboard():
    leaderboard_query = "SELECT distinct name, score, rank(score) OVER (ORDER BY score DESC) as ranking FROM leaderboard"
    cursorl = connection.cursor()
    cursorl.execute(leaderboard_query)
    result = cursorl.fetchall()
    return result


wrong = 0  # Set a limit for wrong guesses
score = 0
incorrect_guesses = 0

airport_name = airport()

while score != 446:

    print(f"What country is this airport located in: {airport_name}")

    country = str.casefold(countryname(airport_name))

    guess = str.casefold(input("Input your guess: \n"))

    if guess != country:
        print("\nYour guess was wrong! Try again: \n")
        incorrect_guesses += 1
        wrong += 1

        if wrong == 1:
            print(f"Here is first hint! This country is located in {hint1(airport_name)}")

        if wrong == 2:
            print(f"Here is second hint! This airport is located in {hint2(airport_name)}")

        if wrong == 3:
            print("You've used up all your hints.")

        if wrong > 2:
            print(f"Continent: {hint1(airport_name)}")
            print(f"City: {hint2(airport_name)}")
            print("\n")

    else:
        print("Correct!")
        score += 1
        wrong = 0
        airport_name = airport()
