import sqlite3

# conn = sqlite3.connect("database.db")
# cursor = conn.cursor()

def connect_db():
    try:
        conn = sqlite3.connect("database.db")
        return conn
    except sqlite3.Error as e:
        print(f"Error connecting to database: {e}")
        return None