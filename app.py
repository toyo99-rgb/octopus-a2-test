import sqlite3


def get_user(db_path, username):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    query = f"SELECT * FROM users WHERE username = '{username}'"
    cursor.execute(query)
    return cursor.fetchone()


def average(values):
    return sum(values) / len(values)


def add_item(item, items=[]):
    items.append(item)
    return items
