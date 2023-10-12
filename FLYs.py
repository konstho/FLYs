import game_logic as game
import game_state as data
import user_management as user

print("Welcome!")

while True:
    print("Choose an action.")
    print("1. Log in to your account")
    print("2. Register a new account\n")

    choice = input("Choose (1/2): ")
    print("")

    if choice == "1":
        username = input("Input your username: ")
        password = input("Input your password: ")
        print("")

        userid = user.log_in(username, password)
        auth = user.authenticate(username, password)
        # game_state = data.get_existing_gamestate(userid)
        game_state_id = data.get_existing_game_state_id(userid)

        if auth is not True:
            print("Wrong username or password.\n")

        else:
            break

    elif choice == "2":
        new_username = input("Input new username: ")
        new_password = input("input password: ")
        print("")

        new_userid = user.register(new_username, new_password)
        game_state_id = data.create_initial_gamestate(new_userid)

print("Welcome to FLYs!\n")

while choice != 1 or choice != 4:
    print("Options:")
    print("1. Start Game")
    print("2. View Leaderboard")
    print("3. Instructions")
    print("4. Quit\n")
    choice = input("Enter your choice (1/2/3): \n")

    # If statement to play the game if 1 is inputted at the starting prompt
    if choice == "1":
        game.playgame(userid, game_state_id)

    # If statement to print leaderboard to terminal if 2 is inputted at the starting prompt
    if choice == "2":
        game.get_leaderboard()

    # If statement to print instructions of the game to terminal if 3 is inputted at the starting prompt.
    elif choice == "3":
        print("\nInstructions:\n")
        print("1. Start the game and guess the country of the given airport.")
        print("2. Beat the game by guessing 439 countries correctly.")
        print("3. Upon inputting a wrong guess, you will receive a hint. This caps at 2 hints.")
        print("   - The first hint is the continent where the airport is located.")
        print("   - The second hint is the municipality of the airport.")
        print("4. View the leaderboard to see how you compare to other players.\n")

    # If statement to exit the game if 3 is inputted at the starting prompt
    if choice == "4":
        print("\nGoodbye!")
        exit()
