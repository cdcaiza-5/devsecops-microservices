"""Intentional SQL injection fixture for the isolated E02 demonstration branch."""


def find_user(cursor, username: str):
    # Deliberately unsafe demo: the E02 pipeline should flag this interpolation.
    cursor.execute(f"SELECT id, username FROM users WHERE username = '{username}'")
    return cursor.fetchone()