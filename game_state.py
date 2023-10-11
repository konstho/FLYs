from sql_connection import connection


def create_initial_gamestate(userid):
    cursor = connection.cursor(buffered=True)
    cursor.execute(
        "INSERT INTO game_state (user_id, score, total_incorrect, current_incorrect, airport_ident) VALUES (%s, 0, 0, 0, NULL) RETURNING id",
        (userid,),
    )
    game_state_id = cursor.fetchone()
    return game_state_id[0] if game_state_id else None


def get_existing_gamestate(userid):
    cursor = connection.cursor(buffered=True)
    cursor.execute(
        "SELECT score, total_incorrect, current_incorrect, airport_ident FROM game_state where user_id = %s",
        (userid,),
    )
    game_state = cursor.fetchone()
    return game_state[0] if game_state else None


def get_existing_game_state_id(userid):
    cursor = connection.cursor(buffered=True)
    cursor.execute("select id from game_state where user_id = %s", (userid,))
    game_state_id = cursor.fetchone()
    return game_state_id if game_state_id else None


def update_gamestate(score, total_incorrect, current_incorrect, airport_ident, userid):
    cursor = connection.cursor(buffered=True)
    cursor.execute(
        "UPDATE game_state SET score = %s, total_incorrect = %s, current_incorrect = %s, airport_ident = %s where user_id = %s",
        (score, total_incorrect, current_incorrect, airport_ident, userid),
    )


def insert_into_selected_airports(game_state_id, airport_ident):
    cursor = connection.cursor(buffered=True)
    cursor.execute(
        "INSERT INTO selected_airports (airport_ident) VALUES (%s) where game_state_id = %s",
        (airport_ident, game_state_id),
    )
