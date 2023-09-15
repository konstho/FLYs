import pygame
import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    port=3306,
    database="flight_game",
    user="root",
    password="",
    autocommit=True
)

screen_name = str(input("Syötä käyttäjä nimesi: "))
