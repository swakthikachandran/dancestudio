import sqlite3
import os

DATABASE = 'database.db'

def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    if not os.path.exists(DATABASE):
        with sqlite3.connect(DATABASE) as conn:
            with open('schema.sql', 'r') as f:
                conn.executescript(f.read())
        print("Initialized the database.")
    else:
        print("Database already exists.")

if __name__ == '__main__':
    init_db()
