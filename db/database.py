# SQLite connection setup
import sqlite3
import os

def get_db_connection():
    return sqlite3.connect(os.getenv('DB_PATH'), check_same_thread=False)

def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT UNIQUE,
        password TEXT)''')
    conn.commit()
    conn.close()
