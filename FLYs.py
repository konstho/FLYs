import mysql.connector
import random

connection = mysql.connector.connect(
    host="localhost",
    port=3306,
    database="flight_game",
    user="root",
    password="Qabone1.",
    autocommit=True
)

screen_name = str(input("Syötä käyttäjänimesi: "))

airports = ["FR-0321",
            "EFWB",
            "LIRF",
            "HCMM",
            "CU-0007",
            "GMMT",
            "EGXG",
            "MVJ",
            "YSCB",
            "MX-1544"]

upperlimit = len(airports)
points = 0
wrong = 0


while points != 10:

    if wrong == 2:
        print("Hävisit!")
        break

    selected_airport = random.choice(airports)

    sql_1 = f"select name from airport where ident = '{selected_airport}'"

    cursor = connection.cursor()
    cursor.execute(sql_1)
    result1 = cursor.fetchone()

    for airport in result1:
        print(f"Missä maassa sijaitsee {airport}?")

        sql_2 = f"select country.name from country left join airport on airport.iso_country = country.iso_country where ident = '{selected_airport}'"

        cursor = connection.cursor()
        cursor.execute(sql_2)
        result2 = cursor.fetchone()

        guess = str(input(""))

        for country in result2:
            while guess.casefold() != country.casefold() and wrong != 2:
                wrong += 1
                print("Väärin. Arvaa uudelleen!\n"
                      f"Yrityksiä jäljellä: {3 - wrong}")
                # print("Vihje") Tähän vihje.
                guess = str(input(""))

            if guess.casefold() == country.casefold():
                points += 1
                airports.remove(selected_airport)
                print("Oikein!")
                break
                
else:
    print("Voitit!")
    
