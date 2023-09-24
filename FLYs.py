import mysql.connector


def countryname():
    country = f"select country.name from country, airport where airport.iso_country = country.iso_country and airport.name = '{airport_name}'"
    cursor = connection.cursor()
    cursor.execute(country)
    country_name = cursor.fetchone()
    return country_name


def hint1():
    hint = f"select continent from airport where name = '{airport_name}'"
    cursor = connection.cursor()
    cursor.execute(hint)
    hint = cursor.fetchone()
    for i in hint:
        print(f"{i}")
        return hint1


def hint2():
    hint = f"select municipality from airport where name ='{airport_name}'"
    cursor = connection.cursor()
    cursor.execute(hint)
    result = cursor.fetchone()
    for i in result:
        print(f"{i}")
        return hint2


def getleaderboard():
    leaderboard = f"select distinct name, score, rank(score) from leaderboard"
    cursor = connection.cursor()
    cursor.execute(leaderboard)
    result = cursor.fetchone()
    for i in result:
        print(f"{i[1]:<10} {i[2]}")


connection = mysql.connector.connect(
    host="localhost",
    port=3306,
    database="flight_game",
    user="root",
    password="1390",
    autocommit=True
)

username = str.lower(input("Input your username: "))

airport = f"select name from airport where type ='large_airport' order by rand(ident)"
cursor = connection.cursor()
cursor.execute(airport)
airport_name = cursor.fetchone()
for i in airport_name:
    print(f"{i}")
