
# Import the database connection function
from database.connection import get_connection


# Retrieve all teacher records
def get_all_teachers():

    # Connect to the school database
    conn = get_connection()

    # Execute the query to retrieve teachers
    cursor = conn.cursor()
    cursor.execute("""
        SELECT TeacherID, TeacherName, Department
        FROM Teachers
        ORDER BY TeacherID
    """)

    # Fetch all teacher records
    teachers = cursor.fetchall()

    # Close the database connection
    conn.close()

    # Return the teacher records
    return teachers












# Add a new teacher to the database
def add_teacher(teacher_name, department):

    # Connect to the school database
    conn = get_connection()

    try:
        # Insert the new teacher record
        conn.execute("""
            INSERT INTO Teachers (TeacherName, Department)
            VALUES (?, ?)
        """, (teacher_name, department))

        # Save the database changes
        conn.commit()

        # Return a success message
        return "Teacher added successfully!"

    except Exception as error:
        # Undo changes if an error occurs
        conn.rollback()

        # Return the error message
        return f"Error: {error}"

    finally:
        # Close the database connection
        conn.close()







# Update an existing teacher's information
def update_teacher(teacher_id, teacher_name, department):

    # Connect to the school database
    conn = get_connection()

    try:
        # Update the teacher matching the supplied ID
        cursor = conn.execute("""
            UPDATE Teachers
            SET TeacherName = ?, Department = ?
            WHERE TeacherID = ?
        """, (teacher_name, department, teacher_id))

        # Save the database changes
        conn.commit()

        # Check whether a teacher was updated
        if cursor.rowcount > 0:
            return "Teacher updated successfully!"

        return "Teacher not found."

    except Exception as error:
        # Undo changes if an error occurs
        conn.rollback()

        # Return the error message
        return f"Error: {error}"

    finally:
        # Close the database connection
        conn.close()






# Delete a teacher using their TeacherID
def delete_teacher(teacher_id):

    # Connect to the school database
    conn = get_connection()

    try:
        # Delete the teacher matching the supplied ID
        cursor = conn.execute("""
            DELETE FROM Teachers
            WHERE TeacherID = ?
        """, (teacher_id,))

        # Save the database changes
        conn.commit()

        # Check whether a teacher was deleted
        if cursor.rowcount > 0:
            return "Teacher deleted successfully!"

        return "Teacher not found."

    except Exception as error:
        # Undo changes if an error occurs
        conn.rollback()

        # Return the error message
        return f"Error: {error}"

    finally:
        # Close the database connection
        conn.close()
