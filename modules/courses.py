
# Import the database connection function
from database.connection import get_connection


# Retrieve all courses with their teacher names
def get_all_courses():

    # Connect to the school database
    conn = get_connection()

    # Execute a JOIN query to retrieve course and teacher information
    cursor = conn.cursor()
    cursor.execute("""
        SELECT
            c.CourseID,
            c.CourseName,
            t.TeacherName
        FROM Courses_3NF AS c
        INNER JOIN Teachers AS t
            ON c.TeacherID = t.TeacherID
        ORDER BY c.CourseID
    """)

    # Fetch all course records
    courses = cursor.fetchall()

    # Close the database connection
    conn.close()

    # Return the retrieved courses
    return courses







# Add a new course to the database
def add_course(course_name, teacher_id):

    # Connect to the school database
    conn = get_connection()

    try:
        # Insert a new course with its assigned teacher
        conn.execute("""
            INSERT INTO Courses_3NF (CourseName, TeacherID)
            VALUES (?, ?)
        """, (course_name, teacher_id))

        # Save the database changes
        conn.commit()

        # Return a success message
        return "Course added successfully!"

    except Exception as error:
        # Undo changes if an error occurs
        conn.rollback()

        # Return the error message
        return f"Error: {error}"

    finally:
        # Close the database connection
        conn.close()









# Update an existing course
def update_course(course_id, course_name, teacher_id):

    # Connect to the school database
    conn = get_connection()

    try:
        # Update the course name and assigned teacher
        cursor = conn.execute("""
            UPDATE Courses_3NF
            SET CourseName = ?, TeacherID = ?
            WHERE CourseID = ?
        """, (course_name, teacher_id, course_id))

        # Save the database changes
        conn.commit()

        # Check whether a course was updated
        if cursor.rowcount > 0:
            return "Course updated successfully!"

        return "Course not found."

    except Exception as error:
        # Undo changes if an error occurs
        conn.rollback()

        # Return the error message
        return f"Error: {error}"

    finally:
        # Close the database connection
        conn.close()









# Delete an existing course using its CourseID
def delete_course(course_id):

    # Connect to the school database
    conn = get_connection()

    try:
        # Delete the course matching the supplied ID
        cursor = conn.execute("""
            DELETE FROM Courses_3NF
            WHERE CourseID = ?
        """, (course_id,))

        # Save the database changes
        conn.commit()

        # Check whether a course was deleted
        if cursor.rowcount > 0:
            return "Course deleted successfully!"

        return "Course not found."

    except Exception as error:
        # Undo changes if an error occurs
        conn.rollback()

        # Check whether the error is caused by a foreign key restriction
        if "FOREIGN KEY constraint failed" in str(error):
            return "Cannot delete this course because students are enrolled in it."

        # Return other error messages
        return f"Error: {error}"

    finally:
        # Close the database connection
        conn.close()
