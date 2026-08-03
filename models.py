import sqlite3
import os

DATABASE_PATH = os.path.join(os.path.dirname(__file__), 'database.db')

def get_db_connection():
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Initializes the database using schema.sql if it doesn't already exist."""
    db_exists = os.path.exists(DATABASE_PATH)
    if not db_exists:
        conn = get_db_connection()
        schema_path = os.path.join(os.path.dirname(__file__), 'schema.sql')
        with open(schema_path, 'r') as f:
            conn.executescript(f.read())
        conn.commit()
        conn.close()
        print("Database initialized successfully.")

class Contact:
    def __init__(self, name, email, subject, message, id=None, created_at=None):
        self.id = id
        self.name = name
        self.email = email
        self.subject = subject
        self.message = message
        self.created_at = created_at

    def save(self):
        """Inserts the current contact details into the sqlite database."""
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(
            'INSERT INTO contacts (name, email, subject, message) VALUES (?, ?, ?, ?)',
            (self.name, self.email, self.subject, self.message)
        )
        conn.commit()
        self.id = cursor.lastrowid
        conn.close()
        return self

    @classmethod
    def get_all(cls):
        """Fetches all contact entries from the database."""
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM contacts ORDER BY created_at DESC')
        rows = cursor.fetchall()
        conn.close()
        return [cls(id=row['id'], name=row['name'], email=row['email'], 
                    subject=row['subject'], message=row['message'], 
                    created_at=row['created_at']) for row in rows]
