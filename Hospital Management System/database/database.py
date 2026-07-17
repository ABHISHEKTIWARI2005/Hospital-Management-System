import sqlite3
from sqlite3 import Error

DATABASE_NAME = "database/hospital.db"


def get_connection():
    """
    Creates and returns SQLite database connection.
    """
    try:
        connection = sqlite3.connect(DATABASE_NAME)
        connection.row_factory = sqlite3.Row
        return connection

    except Error as e:
        print("Database Connection Error :", e)
        return None


def close_connection(connection):
    """
    Closes database connection.
    """
    if connection:
        connection.close()


def execute_query(query, values=()):
    """
    INSERT / UPDATE / DELETE Query
    """
    connection = get_connection()

    if connection is None:
        return False

    cursor = connection.cursor()

    try:
        cursor.execute(query, values)
        connection.commit()
        return True

    except Error as e:
        print("Database Error :", e)
        return False

    finally:
        close_connection(connection)


def fetch_all(query, values=()):
    """
    Returns all records.
    """
    connection = get_connection()

    if connection is None:
        return []

    cursor = connection.cursor()

    cursor.execute(query, values)

    data = cursor.fetchall()

    close_connection(connection)

    return data


def fetch_one(query, values=()):
    """
    Returns single record.
    """
    connection = get_connection()

    if connection is None:
        return None

    cursor = connection.cursor()

    cursor.execute(query, values)

    data = cursor.fetchone()

    close_connection(connection)

    return data

# =====================================
# VERIFY USER PASSWORD
# =====================================

def verify_user_password(username, password):

    query = """
    SELECT *
    FROM users
    WHERE username=?
    AND password=?
    """

    return fetch_one(query, (username, password))


# =====================================
# UPDATE USER PASSWORD
# =====================================

def update_user_password(username, new_password):

    query = """
    UPDATE users
    SET password=?
    WHERE username=?
    """

    return execute_query(query, (new_password, username))


# =====================================
# GET USER DETAILS
# =====================================

def get_user(username):

    query = """
    SELECT *
    FROM users
    WHERE username=?
    """

    return fetch_one(query, (username,))