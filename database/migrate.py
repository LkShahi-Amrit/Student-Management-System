
# Import the database connection function
from database.connection import get_connection


# Migrate Enrollments to reference Courses_3NF
def migrate_enrollments():

    # Connect to the database
    conn = get_connection()

    try:
        # Start a transaction
        conn.execute("BEGIN")

        # Create a replacement table with the correct relationships
        conn.execute("""
            CREATE TABLE Enrollments_New (
                StudentID INTEGER NOT NULL,
                CourseID INTEGER NOT NULL,
                Grade TEXT,
                Score INTEGER,
                PRIMARY KEY (StudentID, CourseID),
                FOREIGN KEY (StudentID)
                    REFERENCES Students(StudentID),
                FOREIGN KEY (CourseID)
                    REFERENCES Courses_3NF(CourseID)
            )
        """)

        # Copy existing enrollment records into the new table
        conn.execute("""
            INSERT INTO Enrollments_New
            (StudentID, CourseID, Grade, Score)
            SELECT StudentID, CourseID, Grade, Score
            FROM Enrollments
        """)

        # Remove the old Enrollments table
        conn.execute("DROP TABLE Enrollments")

        # Rename the replacement table
        conn.execute("""
            ALTER TABLE Enrollments_New
            RENAME TO Enrollments
        """)

        # Check foreign key integrity
        violations = conn.execute(
            "PRAGMA foreign_key_check"
        ).fetchall()

        # Stop if any foreign key violations exist
        if violations:
            raise Exception(f"Foreign key violations: {violations}")

        # Save the migration
        conn.commit()

        print("Enrollments migration completed successfully!")

    except Exception as error:
        # Undo all changes if migration fails
        conn.rollback()
        print(f"Migration failed: {error}")

    finally:
        # Close the database connection
        conn.close()


# Run migration when this file is executed directly
if __name__ == "__main__":
    migrate_enrollments()
