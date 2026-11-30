
# Import the database connection function
from database.connection import get_connection


# Retrieve all student records
def get_all_students():

    # Connect to the school database
    conn = get_connection()

    # Execute the SELECT query
    cursor = conn.cursor()
    cursor.execute("""
        SELECT StudentID, StudentName, StudentEmail
        FROM Students
        ORDER BY StudentID
    """)

    # Fetch all student records
    students = cursor.fetchall()

    # Close the database connection
    conn.close()

    # Return the retrieved student records
    return students










# Add a new student to the database
def add_student(student_name, student_email):

    # Connect to the school database
    conn = get_connection()

    try:
        # Insert the new student using parameterized SQL
        conn.execute("""
            INSERT INTO Students (StudentName, StudentEmail)
            VALUES (?, ?)
        """, (student_name, student_email))

        # Save the changes to the database
        conn.commit()

        # Return a success message
        return "Student added successfully!"

    except Exception as error:
        # Undo changes if an error occurs
        conn.rollback()

        # Return the error message
        return f"Error: {error}"

    finally:
        # Close the database connection
        conn.close()











# Update an existing student's information
def update_student(student_id, student_name, student_email):

    # Connect to the school database
    conn = get_connection()

    try:
        # Update the student matching the supplied ID
        cursor = conn.execute("""
            UPDATE Students
            SET StudentName = ?, StudentEmail = ?
            WHERE StudentID = ?
        """, (student_name, student_email, student_id))

        # Save the database changes
        conn.commit()

        # Check whether a student was updated
        if cursor.rowcount > 0:
            return "Student updated successfully!"

        return "Student not found."

    except Exception as error:
        # Undo changes if an error occurs
        conn.rollback()

        # Return the error message
        return f"Error: {error}"

    finally:
        # Close the database connection
        conn.close()








# Delete a student using their StudentID
def delete_student(student_id):

    # Connect to the school database
    conn = get_connection()

    try:
        # Delete the student matching the supplied ID
        cursor = conn.execute("""
            DELETE FROM Students
            WHERE StudentID = ?
        """, (student_id,))

        # Save the database changes
        conn.commit()

        # Check whether a student was deleted
        if cursor.rowcount > 0:
            return "Student deleted successfully!"

        return "Student not found."

    except Exception as error:
        # Undo changes if an error occurs
        conn.rollback()

        # Return the error message
        return f"Error: {error}"

    finally:
        # Close the database connection
        conn.close()
