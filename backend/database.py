import sqlite3
import os
from datetime import datetime

DB_FILE = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'subscriptions.db')

def get_connection():
    return sqlite3.connect(DB_FILE)

def setup_database():
    conn = get_connection()
    cursor = conn.cursor()
    
    # Create the subscriptions table if it doesn't exist
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS subscriptions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            pricing REAL NOT NULL,
            billing_cycle TEXT NOT NULL, -- e.g., 'Monthly', 'Yearly'
            start_date TEXT NOT NULL,
            expiry_date TEXT NOT NULL,
            icon_path TEXT,
            status TEXT DEFAULT 'Active' -- 'Active' or 'Finished'
        )
    ''')
    conn.commit()
    conn.close()

if __name__ == '__main__':
    setup_database()
