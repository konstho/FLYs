import mysql.connector


def selectAirport():
    airport = f"select name from airport where type ='large_airport' order by rand(ident)"
    cursor = connection.cursor()
    cursor.execute(airport)
    result = cursor.fetchone()
    for i in result:
        print(f"{i}")


def countryname():
    country_name = f"select country.name from country, airport where airport.iso_country = country.iso_country and airport.name = '{selectAirport()}'"
    cursor = connection.cursor()
    cursor.execute(country_name)
    result = cursor.fetchone()
    for i in result:
        print(f"{i}")
    return result


connection = mysql.connector.connect(
    host="localhost",
    port=3306,
    database="flight_game",
    user="root",
    password="1390",
    autocommit=True
)

selectAirport()
# countryname()