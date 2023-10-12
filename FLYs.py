import game_logic as game
import game_state as data
import user_management as user

print("Welcome!")

while True:
    print("Choose an action.\n")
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

while choice != 1 or choice != 5:
    print("Options:\n")
    print("1. Start Game")
    print("2. View Leaderboard")
    print("3. Instructions")
    print("4. Erase save file")
    print("5. Quit\n")
    choice = input("Enter your choice (1/2/3/4/5): ")
    print("")

    # If statement to play the game if 1 is inputted at the starting prompt
    if choice == "1":
        game.playgame(userid, game_state_id)

    # If statement to print leaderboard to terminal if 2 is inputted at the starting prompt
    if choice == "2":
        game.get_leaderboard()
        print("")

    # If statement to print instructions of the game to terminal if 3 is inputted at the starting prompt.
    elif choice == "3":
        print(
            "\nInstructions:\n"
            "1. Start the game and guess the country of the given airport.\n"
            "2. Beat the game by guessing 439 countries correctly.\n"
            "3. Upon inputting a wrong guess, you will receive a hint. This caps at 2 hints.\n"
            "   - The first hint is the continent where the airport is located.\n"
            "   - The second hint is the municipality of the airport.\n"
            "4. View the leaderboard to see how you compare to other players.\n"
            "5. If the player completes the game and wants to play again with\n"
            "   the same user, they can choose the 4th option in the main menu to\n"
            "   erase their save file.\n"
        )

    # If statement for erasing userdata if the player wants to
    elif choice == "4":
        decision = input(
            "Are you sure you want to erase your save file? (y/n)\n"
        ).lower()
        if decision == "y":
            data.reset_userdata(userid, game_state_id)
            print("Save data erased successfully!")
        else:
            continue

    # If statement to exit the game if 5 is inputted at the starting prompt
    elif choice == "5":
        print("\nGoodbye!")
        exit()
