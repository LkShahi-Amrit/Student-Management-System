
from database.connection import get_connection


def get_tables():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type = 'table'
        AND name NOT LIKE 'sqlite_%'
    """)

    tables = cursor.fetchall()

    conn.close()

    return tables




from database.connection import get_connection


def get_tables():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type = 'table'
        AND name NOT LIKE 'sqlite_%'
    """)

    tables = cursor.fetchall()
    conn.close()

    return tables


def get_columns(table_name):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(f'PRAGMA table_info("{table_name}")')

    columns = cursor.fetchall()
    conn.close()

    return columns




from database.connection import get_connection


def get_foreign_keys(table_name):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(f'PRAGMA foreign_key_list("{table_name}")')

    foreign_keys = cursor.fetchall()

    conn.close()

    return foreign_keys
