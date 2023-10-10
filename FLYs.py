import game_logic as game
import user_management as user
import game_state as data

while True:

    print("Welcome! Choose an action.\n")
    print("1. Log in to your account")
    print("2. Register a new account\n")

    choice = input("Choice (1/2): ")
    print("")

    if choice == "1":

        username = input("Input your username: ")
        password = input("Input your password: ")
        print("")

        userid = user.log_in(username, password)
        auth = user.authenticate(username, password)
        game_state_id = data.get_existing_gamestate(userid)

        while auth is not True:
            print("Wrong username or password. Try again.\n")
            username = input("Input your username: ")
            password = input("Input your password: ")
            userid = user.log_in(username, password)
            auth = user.authenticate(username, password)

        else:
            break

    elif choice == "2":
        print("\n")
        new_username = input("Input new username: ")
        new_password = input("input password: ")
        print("\n")

        new_userid = user.register(new_username, new_password)
        game_state_id = data.create_initial_gamestate(new_userid)

print("")
print("Welcome to Guess The Country! (Airport Edition)\n")
print("Options:")
print("1. Start Game")
print("2. View Leaderboard")
print("3. Quit\n")

choice = input("Enter your choice (1/2/3): \n")

# If statement to play the game if 1 is inputted at the starting prompt
if choice == "1":
    game.playgame(userid)

# If statement to print leaderboard to terminal if 2 is inputted at the starting prompt
if choice == "2":
    print(game.get_leaderboard())

# If statement to exit the game if 3 is inputted at the starting prompt
if choice == "3":
    exit()
