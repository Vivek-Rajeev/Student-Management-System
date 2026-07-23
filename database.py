"""
database.py
------------
Handles all direct communication with the MySQL database.

Purpose:
    Centralizing database logic here means the rest of the application
    (main.py, student.py) never has to write raw SQL connection code.
    This keeps the project modular and makes it easy to swap databases
    later if needed.

Design:
    - connect_database(): opens and returns a connection.
    - close_connection(): safely closes a connection + cursor.
    - execute_query(): for INSERT / UPDATE / DELETE (no rows returned).
    - fetch_data(): for SELECT statements (rows returned).

All queries elsewhere in the project use parameterized queries
(placeholders like %s) that are passed into these functions —
this prevents SQL Injection attacks.
"""

import mysql.connector
from mysql.connector import Error
from config import DB_CONFIG


def connect_database():
    """
    Open a new connection to the MySQL database using credentials
    from config.py.

    Parameters:
        None

    Returns:
        mysql.connector.connection.MySQLConnection | None:
            A live connection object if successful, otherwise None.
    """
    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        if connection.is_connected():
            return connection
    except Error as e:
        print(f"[Database Error] Could not connect to MySQL: {e}")
        return None


def close_connection(connection, cursor=None):
    """
    Safely close a database cursor (if given) and connection.

    Parameters:
        connection (MySQLConnection): The active database connection.
        cursor (MySQLCursor, optional): The active cursor, if any.

    Returns:
        None
    """
    try:
        if cursor is not None:
            cursor.close()
        if connection is not None and connection.is_connected():
            connection.close()
    except Error as e:
        print(f"[Database Error] Error while closing connection: {e}")


def execute_query(query, params=None):
    """
    Execute an INSERT, UPDATE, or DELETE query (no result set returned).

    Parameters:
        query (str): The parameterized SQL query, e.g.
                      "INSERT INTO students (...) VALUES (%s, %s, ...)"
        params (tuple, optional): Values to safely substitute into the
                                   query placeholders.

    Returns:
        bool: True if the query executed and committed successfully,
              False otherwise.
    """
    connection = connect_database()
    if connection is None:
        return False

    cursor = None
    try:
        cursor = connection.cursor()
        cursor.execute(query, params or ())
        connection.commit()
        return True
    except Error as e:
        print(f"[Database Error] Query execution failed: {e}")
        connection.rollback()
        return False
    finally:
        close_connection(connection, cursor)


def fetch_data(query, params=None, fetch_one=False):
    """
    Execute a SELECT query and return the resulting rows.

    Parameters:
        query (str): The parameterized SQL SELECT query.
        params (tuple, optional): Values to safely substitute into the
                                   query placeholders.
        fetch_one (bool): If True, returns only a single row (or None).
                           If False, returns a list of all matching rows.

    Returns:
        list[tuple] | tuple | None:
            - A list of tuples (rows) when fetch_one is False.
            - A single tuple (row) or None when fetch_one is True.
            - None if the query failed.
    """
    connection = connect_database()
    if connection is None:
        return None

    cursor = None
    try:
        cursor = connection.cursor()
        cursor.execute(query, params or ())
        if fetch_one:
            return cursor.fetchone()
        return cursor.fetchall()
    except Error as e:
        print(f"[Database Error] Query fetch failed: {e}")
        return None
    finally:
        close_connection(connection, cursor)


def student_id_exists(student_id):
    """
    Check whether a given student ID already exists in the database.
    Used to prevent duplicate primary keys before inserting a new student.

    Parameters:
        student_id (int): The student ID to check.

    Returns:
        bool: True if the ID already exists, False otherwise
              (also False if the check itself fails, so calling code
              should still rely on the database's own PRIMARY KEY
              constraint as a final safeguard).
    """
    result = fetch_data(
        "SELECT student_id FROM students WHERE student_id = %s",
        (student_id,),
        fetch_one=True,
    )
    return result is not None
