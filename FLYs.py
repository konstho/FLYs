import functions as fun

while True:

    print("Tervetuloa! Valitse toiminto:")
    print("1. Kirjaudu sisään")
    print("2. Rekisteröidy")

    choice = input("Valintasi (1/2): ")

    if choice == "1":

        username = input("Syötä käyttäjänimi: ")
        password = input("Syötä salasana: ")

        print("Kirjautuminen onnistui!")
        break

    elif choice == "2":

        new_username = input("Syötä uusi käyttäjänimi: ")
        new_password = input("Syötä uusi salasana: ")

        print("Rekisteröityminen onnistui! Voit nyt kirjautua sisään.")

print("options:")
print("1. Start Game")
print("2. View Leaderboard")
print("3. Quit")

choice = input("Enter your choice (1/2/3): ")

# If statement to play the game if 1 is inputed at the starting prompt
if choice == "1":
    fun.playgame()

# If statement to print leaderboard to terminal if 2 is inputed at the starting prompt
if choice == "2":
    print(fun.getleaderboard())

# If statement to exit the game if 3 is inputed at the starting prompt
if choice == "3":
    exit()
