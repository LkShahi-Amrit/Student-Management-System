
import sqlite3
from pathlib import Path

# Get the project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Define the database file location
DB_PATH = BASE_DIR / "school.db"


# Create and return a database connection
def get_connection():

    # Connect to the SQLite database
    conn = sqlite3.connect(DB_PATH)

    # Enable foreign key enforcement for this connection
    conn.execute("PRAGMA foreign_keys = ON")

    # Return the database connection
    return conn
