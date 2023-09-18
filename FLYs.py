import mysql.connector
import random

connection = mysql.connector.connect(
    host="localhost",
    port=3306,
    database="flight_game",
    user="root",
    password="1390",
    autocommit=True
)

screen_name = str(input("Syötä käyttäjänimesi: "))

airports = {1: "FR-0321",
            2: "EFWB",
            3: "LIRF",
            4: "HCMM",
            5: "CU-0007",
            6: "GMMT",
            7: "EGXG",
            8: "MVJ",
            9: "YSCB",
            10: "MX-1544"}

upperlimit = 10
points = 0
wrong = 0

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


while points != 10:

    selected_airport = random.randint(1, upperlimit)

    sql_1 = f"select name from airport where ident = '{airports[selected_airport]}'"

    airport_koodi = airports[selected_airport]

    cursor = connection.cursor()
    cursor.execute(sql_1)
    result1 = cursor.fetchone()

    for airport in result1:
        print(f"Missä maassa sijaitsee {airport}?")

        sql_2 = f"select country.name from country left join airport on airport.iso_country = country.iso_country where ident = '{airports[selected_airport]}'"

        cursor = connection.cursor()
        cursor.execute(sql_2)
        result2 = cursor.fetchone()

        guess = str(input(""))

        for country in result2:
            if guess == country:
                points += 1
                upperlimit -= 1
                print("Oikein!")

            else:
                print("Väärin!")
                if airport_koodi in vihje1:
                    print(f"Vihje: Tämä lentokenttä sijaitsee maanosassa {vihje1[airport_koodi]}")
                wrong += 1

    if wrong == 3:
        print("Hävisit!")
        break
