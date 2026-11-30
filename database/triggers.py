
# Import the database connection function
from database.connection import get_connection


# Create a trigger to record student UPDATE operations
def create_update_trigger():

    # Connect to the school database
    conn = get_connection()

    try:
        # Create the AFTER UPDATE trigger
        conn.execute("""
            CREATE TRIGGER IF NOT EXISTS after_student_update
            AFTER UPDATE ON Students
            FOR EACH ROW
            BEGIN
                INSERT INTO Student_Log
                (StudentID, StudentName, Action, LogDate)
                VALUES (
                    OLD.StudentID,
                    NEW.StudentName,
                    'UPDATE',
                    datetime('now')
                );
            END;
        """)

        # Save the trigger in the database
        conn.commit()

        # Display a success message
        print("UPDATE trigger created successfully!")

    except Exception as error:
        # Undo changes if an error occurs
        conn.rollback()

        # Display the error message
        print(f"Error: {error}")

    finally:
        # Close the database connection
        conn.close()


# Run the function when this file is executed directly
if __name__ == "__main__":
    create_update_trigger()
















# Create a trigger to record student DELETE operations
def create_delete_trigger():

    # Connect to the school database
    conn = get_connection()

    try:
        # Create the AFTER DELETE trigger
        conn.execute("""
            CREATE TRIGGER IF NOT EXISTS after_student_delete
            AFTER DELETE ON Students
            FOR EACH ROW
            BEGIN
                INSERT INTO Student_Log
                (StudentID, StudentName, Action, LogDate)
                VALUES (
                    OLD.StudentID,
                    OLD.StudentName,
                    'DELETE',
                    datetime('now')
                );
            END;
        """)

        # Save the trigger in the database
        conn.commit()

        # Display a success message
        print("DELETE trigger created successfully!")

    except Exception as error:
        # Undo changes if an error occurs
        conn.rollback()

        # Display the error message
        print(f"Error: {error}")

    finally:
        # Close the database connection
        conn.close()




# Run both trigger creation functions when executed directly
if __name__ == "__main__":
    create_update_trigger()
    create_delete_trigger()


