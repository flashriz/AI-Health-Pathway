import mysql.connector
from werkzeug.security import generate_password_hash
from database import init_db

def setup_database():
    # First try to create the database and tables
    try:
        init_db()
        print("Database and tables created successfully!")
    except Exception as e:
        print(f"Error setting up database: {e}")
        return

if __name__ == "__main__":
    setup_database()