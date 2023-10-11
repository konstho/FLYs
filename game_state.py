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
    return game_state if game_state else None


def get_existing_game_state_id(userid):
    cursor = connection.cursor(buffered=True)
    cursor.execute("select id from game_state where user_id = %s", (userid,))
    game_state_id = cursor.fetchone()
    return game_state_id[0] if game_state_id else None


def update_gamestate(score, total_incorrect, current_incorrect, airport_ident, userid):
    cursor = connection.cursor(buffered=True)
    cursor.execute(
        f"UPDATE game_state SET score = '{score}', total_incorrect = '{total_incorrect}', current_incorrect = '{current_incorrect}', airport_ident = '{airport_ident}' where user_id = '{userid}'"
    )


def insert_into_selected_airports(airport_ident, game_state_id):
    cursor = connection.cursor(buffered=True)
    cursor.execute(
        f"INSERT INTO selected_airports (airport_ident, game_state_id) VALUES ('{airport_ident}', {game_state_id})"
        )

