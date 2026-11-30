
# Import the database connection function
from database.connection import get_connection

# Import Path to locate the SQL trigger file
from pathlib import Path


# Get the project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Define the location of the activity trigger SQL file
TRIGGER_FILE = BASE_DIR / "activity_triggers.sql"


# Initialize the database for the application
def initialize_database():

    # Connect to the database
    conn = get_connection()

    try:
        # Create the Students table
        conn.execute("""
            CREATE TABLE IF NOT EXISTS Students (
                StudentID INTEGER PRIMARY KEY AUTOINCREMENT,
                StudentName TEXT NOT NULL,
                StudentEmail TEXT UNIQUE NOT NULL
            )
        """)

        # Create the Teachers table
        conn.execute("""
            CREATE TABLE IF NOT EXISTS Teachers (
                TeacherID INTEGER PRIMARY KEY AUTOINCREMENT,
                TeacherName TEXT NOT NULL,
                Department TEXT NOT NULL
            )
        """)

        # Create the Courses_3NF table
        conn.execute("""
            CREATE TABLE IF NOT EXISTS Courses_3NF (
                CourseID INTEGER PRIMARY KEY AUTOINCREMENT,
                CourseName TEXT UNIQUE NOT NULL,
                TeacherID INTEGER NOT NULL,
                FOREIGN KEY (TeacherID)
                    REFERENCES Teachers(TeacherID)
            )
        """)

        # Create the Enrollments table
        conn.execute("""
            CREATE TABLE IF NOT EXISTS Enrollments (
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

        # Create the Activity_Log table
        conn.execute("""
            CREATE TABLE IF NOT EXISTS Activity_Log (
                LogID INTEGER PRIMARY KEY AUTOINCREMENT,
                TableName TEXT NOT NULL,
                RecordID INTEGER NOT NULL,
                RecordName TEXT NOT NULL,
                Action TEXT NOT NULL,
                Details TEXT,
                LogDate TEXT NOT NULL
            )
        """)

        # -------------------------------------------------
        # INSERT FICTIONAL SAMPLE DATA
        # -------------------------------------------------

        # Insert sample students only when the table is empty
        if conn.execute(
            "SELECT COUNT(*) FROM Students"
        ).fetchone()[0] == 0:

            conn.executemany("""
                INSERT INTO Students (StudentName, StudentEmail)
                VALUES (?, ?)
            """, [
                ("Aoi Tanaka", "aoi@example.com"),
                ("Haruto Sato", "haruto@example.com"),
                ("Yuki Suzuki", "yuki@example.com"),
                ("Mika Watanabe", "mika@example.com"),
                ("Ren Kobayashi", "ren@example.com")
            ])

        # Insert sample teachers only when the table is empty
        if conn.execute(
            "SELECT COUNT(*) FROM Teachers"
        ).fetchone()[0] == 0:

            conn.executemany("""
                INSERT INTO Teachers (TeacherName, Department)
                VALUES (?, ?)
            """, [
                ("Mr. Sato", "Mathematics"),
                ("Ms. Lee", "Science"),
                ("Mr. Tanaka", "English")
            ])

        # Insert sample courses only when the table is empty
        if conn.execute(
            "SELECT COUNT(*) FROM Courses_3NF"
        ).fetchone()[0] == 0:

            # Retrieve teacher IDs for the sample courses
            teacher_ids = {
                name: conn.execute(
                    "SELECT TeacherID FROM Teachers WHERE TeacherName = ?",
                    (name,)
                ).fetchone()[0]
                for name in ["Mr. Sato", "Ms. Lee", "Mr. Tanaka"]
            }

            conn.executemany("""
                INSERT INTO Courses_3NF (CourseName, TeacherID)
                VALUES (?, ?)
            """, [
                ("Mathematics", teacher_ids["Mr. Sato"]),
                ("Physics", teacher_ids["Ms. Lee"]),
                ("English", teacher_ids["Mr. Tanaka"]),
                ("Advanced Database Design", teacher_ids["Ms. Lee"])
            ])

        # Insert sample enrollments only when the table is empty
        if conn.execute(
            "SELECT COUNT(*) FROM Enrollments"
        ).fetchone()[0] == 0:

            # Retrieve student IDs using their sample email addresses
            student_ids = {
                email: conn.execute(
                    "SELECT StudentID FROM Students WHERE StudentEmail = ?",
                    (email,)
                ).fetchone()[0]
                for email in [
                    "aoi@example.com",
                    "haruto@example.com",
                    "yuki@example.com",
                    "mika@example.com",
                    "ren@example.com"
                ]
            }

            # Retrieve course IDs using their course names
            course_ids = {
                name: conn.execute(
                    "SELECT CourseID FROM Courses_3NF WHERE CourseName = ?",
                    (name,)
                ).fetchone()[0]
                for name in [
                    "Mathematics",
                    "Physics",
                    "English",
                    "Advanced Database Design"
                ]
            }

            # Insert sample enrollments with scores and grades
            conn.executemany("""
                INSERT INTO Enrollments
                (StudentID, CourseID, Grade, Score)
                VALUES (?, ?, ?, ?)
            """, [
                (student_ids["aoi@example.com"],
                 course_ids["Mathematics"], "A+", 98),

                (student_ids["aoi@example.com"],
                 course_ids["Physics"], "A", 92),

                (student_ids["haruto@example.com"],
                 course_ids["Mathematics"], "B+", 87),

                (student_ids["haruto@example.com"],
                 course_ids["English"], "B", 82),

                (student_ids["yuki@example.com"],
                 course_ids["Physics"], "C+", 77),

                (student_ids["mika@example.com"],
                 course_ids["English"], "C", 72),

                (student_ids["ren@example.com"],
                 course_ids["Advanced Database Design"], "D", 63),

                (student_ids["yuki@example.com"],
                 course_ids["Advanced Database Design"], None, None)
            ])

        # Save the table creation and sample records
        conn.commit()

        # -------------------------------------------------
        # CREATE THE 12 ACTIVITY LOG TRIGGERS
        # -------------------------------------------------

        # Read the existing trigger definitions from the SQL file
        trigger_sql = TRIGGER_FILE.read_text(encoding="utf-8")

        # Execute all trigger creation statements
        conn.executescript(trigger_sql)

        # Display a success message
        print("Database initialized successfully!")

    except Exception as error:
        # Undo uncommitted changes if an error occurs
        conn.rollback()

        # Display the error message
        print(f"Database initialization failed: {error}")

        # Raise the error so the application does not continue
        raise

    finally:
        # Always close the database connection
        conn.close()


# Run initialization when this file is executed directly
if __name__ == "__main__":
    initialize_database()
