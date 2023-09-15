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
points = 0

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

selected_country = random.randint(1, 10)

sql_1 = f"select name from airport where ident = '{airports[selected_country]}' "

cursor = connection.cursor()
cursor.execute(sql_1)
result1 = cursor.fetchone()

sql_2 = f"select country.name from country left join airport on airport.iso_country = country.iso_country where ident = '{airports[selected_country]}'"

cursor = connection.cursor()
cursor.execute(sql_2)
result2 = cursor.fetchone()

for i in result1:
     print(i)

for i in result2:
    print(i)
