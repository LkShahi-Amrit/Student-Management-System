
# Import the database connection function
from database.connection import get_connection



# Calculate the grade automatically from the score
def calculate_grade(score):

    # Return None when the exam has not been graded yet
    if score is None:
        return None

    # Check that the score is within the valid range
    if not 0 <= score <= 100:
        raise ValueError("Score must be between 0 and 100.")

    # Return the grade based on the agreed grading scale
    if score >= 95:
        return "A+"
    elif score >= 90:
        return "A"
    elif score >= 85:
        return "B+"
    elif score >= 80:
        return "B"
    elif score >= 75:
        return "C+"
    elif score >= 70:
        return "C"
    elif score >= 65:
        return "D+"
    elif score >= 60:
        return "D"
    else:
        return "F"



# Retrieve all enrollment records with student and course names
def get_all_enrollments():

    # Connect to the school database
    conn = get_connection()

    try:
        # Execute a JOIN query to retrieve enrollment details
        cursor = conn.cursor()
        cursor.execute("""
            SELECT
                e.StudentID,
                s.StudentName,
                e.CourseID,
                c.CourseName,
                e.Grade,
                e.Score
            FROM Enrollments AS e
            INNER JOIN Students AS s
                ON e.StudentID = s.StudentID
            INNER JOIN Courses_3NF AS c
                ON e.CourseID = c.CourseID
            ORDER BY e.StudentID, e.CourseID
        """)

        # Fetch all enrollment records
        enrollments = cursor.fetchall()

        # Return the enrollment records
        return enrollments

    finally:
        # Always close the database connection
        conn.close()


# Add a new student enrollment
def add_enrollment(student_id, course_id, score):

    # Connect to the school database
    conn = get_connection()

    try:
        # Calculate the grade automatically
        grade = calculate_grade(score)

        # Insert the enrollment with calculated grade and entered score
        conn.execute("""
            INSERT INTO Enrollments
            (StudentID, CourseID, Grade, Score)
            VALUES (?, ?, ?, ?)
        """, (student_id, course_id, grade, score))

        # Save the database changes
        conn.commit()

        # Return a success message
        return "Enrollment added successfully!"

    except Exception as error:
        # Undo changes if an error occurs
        conn.rollback()

        # Return the error message
        return f"Error: {error}"

    finally:
        # Close the database connection
        conn.close()


# Update an existing enrollment's score and automatically calculated grade
def update_enrollment(student_id, course_id, score):

    # Connect to the school database
    conn = get_connection()

    try:
        # Calculate the new grade from the score
        grade = calculate_grade(score)

        # Update the enrollment matching both primary key columns
        cursor = conn.execute("""
            UPDATE Enrollments
            SET Grade = ?, Score = ?
            WHERE StudentID = ? AND CourseID = ?
        """, (grade, score, student_id, course_id))

        # Save the database changes
        conn.commit()

        # Check whether an enrollment was updated
        if cursor.rowcount > 0:
            return "Enrollment updated successfully!"

        return "Enrollment not found."

    except Exception as error:
        # Undo changes if an error occurs
        conn.rollback()

        # Return the error message
        return f"Error: {error}"

    finally:
        # Close the database connection
        conn.close()


# Delete an enrollment using StudentID and CourseID
def delete_enrollment(student_id, course_id):

    # Connect to the school database
    conn = get_connection()

    try:
        # Delete the enrollment matching both primary key columns
        cursor = conn.execute("""
            DELETE FROM Enrollments
            WHERE StudentID = ? AND CourseID = ?
        """, (student_id, course_id))

        # Save the database changes
        conn.commit()

        # Check whether an enrollment was deleted
        if cursor.rowcount > 0:
            return "Enrollment deleted successfully!"

        return "Enrollment not found."

    except Exception as error:
        # Undo changes if an error occurs
        conn.rollback()

        # Return the error message
        return f"Error: {error}"

    finally:
        # Close the database connection
        conn.close()
