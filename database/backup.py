
import shutil
from pathlib import Path

# Get the project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Define the original database location
DB_PATH = BASE_DIR / "school.db"

# Define the backup file location
BACKUP_PATH = BASE_DIR / "school_backup.db"


# Create a backup of the database
def create_backup():

    # Copy the original database to the backup file
    shutil.copy2(DB_PATH, BACKUP_PATH)

    # Display the backup location
    print(f"Database backup created: {BACKUP_PATH}")


# Run the backup function when this file is executed directly
if __name__ == "__main__":
    create_backup()
