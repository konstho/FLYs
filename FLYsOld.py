import random

import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    port=3306,
    database="flight_game",
    user="root",
    password="1390",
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
            "RJTT",
            "MX-1544"]

vihje1 = {
    "FR-0321": "Eurooppa",
    "EFWB": "Eurooppa",
    "LIRF": "Eurooppa",
    "HCMM": "Itä-Afrikka",
    "CU-0007": "Karibian alue",
    "GMMT": "Pohjois-Afrikka",
    "EGXG": "Eurooppa",
    "MVJ": "Pohjois-Amerikka",
    "RJTT": "Aasia",
    "MX-1544": "Pohjois-Amerikka",
}

vihje2 = {
    "FR-0321": "Eiffel-torni",
    "EFWB": "Vohvelit ja kalja",
    "LIRF": "Pizza",
    "HCMM": "Merirosvot",
    "CU-0007": "Sikarit ja lämpö",
    "GMMT": "Tee",
    "EGXG": "Harry Potter",
    "MVJ": "Aseita ja liikalihavuus",
    "RJTT": "Anime",
    "MX-1544": "Tacos"
}

upperlimit = len(airports)
points = 0
wrong = 0
max = 10

while points != 10:

    if wrong == 2:
        print("\n"
              "Hävisit!")
        print(f"Pisteet: {points} / {max}")
        break

    selected_airport = random.choice(airports)

    sql_1 = f"select name from airport where ident = '{selected_airport}'"

    airport_koodi = selected_airport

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
                if wrong == 1:
                    print(f"Vihje: Tämä lentokenttä sijaitsee maanosassa: {vihje1[airport_koodi]}")

                if wrong == 2:
                    print(f"Vihje: Tunnistettavia asioita tästä maasta: {vihje2[airport_koodi]}")

                guess = str(input(""))

            if guess.casefold() == country.casefold():
                points += 1
                airports.remove(selected_airport)
                print("Oikein!")
                print("\n")
                wrong = 0
                break

else:
    print("\n"
          "Voitit!")                                                                                                                                                 
