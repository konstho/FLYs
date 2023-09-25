import mysql.connector


def countryname(airport_name):
    country = f"select country.name from country, airport where airport.iso_country = country.iso_country and airport.name = '{airport_name}'"
    cursorc = connection.cursor()
    cursorc.execute(country)
    country_name = cursorc.fetchone()
    return country_name


def hint1():
    hint = f"select continent from airport where name = '{airport_name}'"
    cursorh1 = connection.cursor()
    cursorh1.execute(hint)
    hint = cursorh1.fetchone()
    for i in hint:
        print(f"{i}")
        return hint1


def hint2():
    hint = f"select municipality from airport where name ='{airport_name}'"
    cursorh2 = connection.cursor()
    cursorh2.execute(hint)
    result = cursorh2.fetchone()
    for i in result:
        print(f"{i}")
        return hint2


def getleaderboard():
    leaderboard = f"select distinct name, score, rank(score) from leaderboard"
    cursorl = connection.cursor()
    cursorl.execute(leaderboard)
    result = cursorl.fetchone()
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

airport = f"select name from airport where type = 'large_airport' order by rand(ident) limit 1"
cursora = connection.cursor()
cursora.execute(airport)
airport_name = cursora.fetchone()
for i in airport_name:
    print(f"{i}")
