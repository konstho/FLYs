import mysql.connector

# Create a MySQL connection
connection = mysql.connector.connect(
    host="localhost",
    port=3306,
    database="flight_game",
    user="root",
    password="1390",
    autocommit=True
)


# Function to get country name for a given airport
def countryname(airport_name):
    country_query = f"SELECT country.name FROM country, airport WHERE airport.iso_country = country.iso_country AND airport.name = '{airport_name}'"
    cursorc = connection.cursor()
    cursorc.execute(country_query)
    country_name = cursorc.fetchone()
    return country_name[0] if country_name else None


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


# Get a random large airport and print its name
airport_query = "SELECT name FROM airport WHERE type = 'large_airport' ORDER BY RAND() LIMIT 1"
cursora = connection.cursor()
cursora.execute(airport_query)
airport_name = cursora.fetchone()

if airport_name:
    airport_name = airport_name[0]
    print(f"Random large airport: {airport_name}")
    print(f"country: {countryname(airport_name)}")

wrong = 0
guess = str.casefold(input("Input your guess: "))

while guess != str.casefold(countryname(airport_name)):
    print("\n"
          "Your guess was wrong! Try again: \n"
          "")
    wrong += 1
    if wrong == 1:
        print(hint1(airport_name))
        guess = input("Syötteesi oli väärin! Kokeilie uudestaan: ")
    if guess == 2:
        print(hint2(airport_name))
        guess = input("Syötteesi oli väärin! Kokeilie uudestaan: ")

else:
    print("Oikein!")
    wrong = 0

# Close the MySQL connection
connection.close()
