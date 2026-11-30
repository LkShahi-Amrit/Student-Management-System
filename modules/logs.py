
# Import the database connection function
from database.connection import get_connection


# Retrieve all activity records from the central Activity_Log table
def get_all_logs():

    # Connect to the school database
    conn = get_connection()

    try:
        # Create a database cursor
        cursor = conn.cursor()

        # Retrieve all activity records, newest first
        cursor.execute("""
            SELECT
                LogID,
                TableName,
                Action,
                RecordName,
                Details,

                -- Convert UTC time to Japan Standard Time (JST)
                strftime(
                    '%Y-%m-%d %H:%M',
                    LogDate,
                    '+9 hours'
                )

            FROM Activity_Log

            -- Display the newest activity first
            ORDER BY LogID DESC
        """)

        # Fetch all activity records
        logs = cursor.fetchall()

        # Return the retrieved records
        return logs

    finally:
        # Always close the database connection
        conn.close()
