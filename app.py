
# ==========================================
# 1. IMPORT REQUIRED LIBRARIES AND FUNCTIONS
# ==========================================



# Import the database initialization function
from database.initialize import initialize_database




# Import Streamlit to build the web application
import streamlit as st

# Import Path to locate project files and folders
from pathlib import Path



# Import student functions for displaying and managing student records
from modules.students import get_all_students, add_student, update_student, delete_student

# Import course functions for managing course records
from modules.courses import get_all_courses, add_course, update_course, delete_course

# Import teacher functions for managing teacher records
from modules.teachers import get_all_teachers, add_teacher, update_teacher, delete_teacher

# Import Enrollment CRUD functions
from modules.enrollments import get_all_enrollments, add_enrollment, update_enrollment, delete_enrollment


# Import pandas for displaying log records in a table
import pandas as pd


# Import Enrollment CRUD functions
from modules.enrollments import get_all_enrollments, add_enrollment, update_enrollment, delete_enrollment,calculate_grade

# Import the function for retrieving activity log records
from modules.logs import get_all_logs



# ==========================================
# 2. PAGE CONFIGURATION AND CSS
# ==========================================

# Configure the browser page
st.set_page_config(
    page_title="Student Management System",
    page_icon="🎓",
    layout="wide"
)




# Initialize the database only once during the application session
@st.cache_resource
def setup_database():

    # Create database tables and insert sample data if needed
    initialize_database()


# Run database initialization before loading application data
setup_database()




# Get the project root directory
BASE_DIR = Path(__file__).resolve().parent

# Define the CSS file location
CSS_FILE = BASE_DIR / "static" / "css" / "style.css"


# Load and apply the custom CSS
def load_css():

    # Read the CSS file
    with open(CSS_FILE, "r", encoding="utf-8") as file:
        css = file.read()

    # Apply the CSS to the Streamlit application
    st.markdown(
        f"<style>{css}</style>",
        unsafe_allow_html=True
    )


# Load the custom styling first
load_css()



# ==========================================
# 3. STUDENT POPUP FOR ADDING RECORDS
# ==========================================

# Create a popup dialog for adding a new student
@st.dialog("Add New Student")
def add_student_dialog():

    # Display the student name input field
    student_name = st.text_input("Student Name")

    # Display the student email input field
    student_email = st.text_input("Student Email")

    # Create two columns for Save and Cancel buttons
    save_col, cancel_col = st.columns(2)

    # Display the Save button
    with save_col:
        if st.button("Save", key="add_student_save", width="stretch"):

            # Check that both fields contain values
            if student_name.strip() and student_email.strip():

                # Insert the new student into the database
                result = add_student(student_name, student_email)

                # Display the database operation result
                st.success(result)

                # Refresh the dashboard
                st.rerun()

            else:
                # Display a warning when a field is empty
                st.warning(
                    "Please enter both student name and email."
                )

    # Display the Cancel button
    with cancel_col:
        if st.button("Cancel", key="add_student_cancel", width="stretch"):

            # Close the dialog
            st.rerun()





# ==========================================
# 4. STUDENT POPUP FOR UPDATING RECORDS
# ==========================================

# Create a popup dialog for updating an existing student
@st.dialog("Update Student")
def update_student_dialog(student):

    # Display the student's current name
    student_name = st.text_input("Student Name", value=student[1])

    # Display the student's current email
    student_email = st.text_input("Student Email", value=student[2])

    # Create two columns for Save and Cancel buttons
    save_col, cancel_col = st.columns(2)

    # Display the green Save button
    with save_col:
        if st.button("Save", key="update_student_save",
                    type="primary", width="stretch"):

            # Update the student record
            result = update_student(
                student[0],
                student_name,
                student_email
            )

            # Display the result
            st.success(result)

            # Refresh the dashboard
            st.rerun()

    # Display the red Cancel button
    with cancel_col:
        if st.button("Cancel", key="update_student_cancel",
                     type="secondary", width="stretch"):

            # Close the popup without saving
            st.rerun()













# Display a confirmation dialog before deleting a student
@st.dialog("Delete Student")
def delete_student_dialog(student):

    # Show the student name
    st.write(f"Are you sure you want to delete **{student[1]}**?")

    # Create Delete and Cancel buttons
    col1, col2 = st.columns(2)

    with col1:
        if st.button("Delete", key="delete_student_confirm", type="primary", width="stretch"):

            # Delete the selected student using their ID
            result = delete_student(student[0])

            # Show the result and refresh the page
            st.success(result)
            st.rerun()

    with col2:
        if st.button("Cancel", key="delete_student_cancel", width="stretch"):

            # Close the dialog without deleting
            st.rerun()





















# ==========================================
# 5. TEACHER POPUP FOR ADDING RECORDS
# ==========================================

# Create a popup dialog for adding a new teacher
@st.dialog("Add New Teacher")
def add_teacher_dialog():

    # Display the teacher name input field
    teacher_name = st.text_input("Teacher Name")

    # Display the department input field
    department = st.text_input("Department")

    # Create two columns for Save and Cancel buttons
    save_col, cancel_col = st.columns(2)

    # Display the Save button
    with save_col:
        if st.button(
            "Save",
            key="add_teacher_save",
            width="stretch"
        ):

            # Check that both fields contain values
            if teacher_name.strip() and department.strip():

                # Insert the new teacher into the database
                result = add_teacher(teacher_name, department)

                # Display the database operation result
                st.success(result)

                # Refresh the dashboard
                st.rerun()

            else:
                # Display a warning when a field is empty
                st.warning(
                    "Please enter both teacher name and department."
                )

    # Display the Cancel button
    with cancel_col:
        if st.button(
            "Cancel",
            key="add_teacher_cancel",
            width="stretch"
        ):

            # Close the dialog
            st.rerun()





# Create a popup dialog for updating an existing teacher
@st.dialog("Update Teacher")
def update_teacher_dialog(teacher):

    # Display the selected teacher's current name
    teacher_name = st.text_input(
        "Teacher Name",
        value=teacher[1]
    )

    # Display the selected teacher's current department
    department = st.text_input(
        "Department",
        value=teacher[2]
    )

    # Create two columns for Save and Cancel buttons
    save_col, cancel_col = st.columns(2)

    # Display the Save button
    with save_col:
        if st.button("Save", key="update_teacher_save", width="stretch"):

            # Check that both fields contain values
            if teacher_name.strip() and department.strip():

                # Update the selected teacher using their ID
                result = update_teacher(
                    teacher[0],
                    teacher_name,
                    department
                )

                # Display the database operation result
                st.success(result)

                # Refresh the dashboard
                st.rerun()

            else:
                # Display a warning when a field is empty
                st.warning("Please enter both teacher name and department.")

    # Display the Cancel button
    with cancel_col:
        if st.button("Cancel", key="update_teacher_cancel", width="stretch"):

            # Close the dialog without updating
            st.rerun()








# Create a confirmation dialog before deleting a teacher
@st.dialog("Delete Teacher")
def delete_teacher_dialog(teacher):

    # Show the selected teacher's name
    st.write(f"Are you sure you want to delete **{teacher[1]}**?")

    # Create two columns for Delete and Cancel buttons
    col1, col2 = st.columns(2)

    # Display the Delete button
    with col1:
        if st.button("Delete", key="delete_teacher_confirm", type="primary", width="stretch"):

            # Delete the selected teacher using their ID
            result = delete_teacher(teacher[0])

            # Display the database operation result
            st.success(result)

            # Refresh the dashboard
            st.rerun()

    # Display the Cancel button
    with col2:
        if st.button("Cancel", key="delete_teacher_cancel", width="stretch"):

            # Close the dialog without deleting
            st.rerun()















# ==========================================
# 6. ENROLLMENT POPUP FOR ADDING RECORDS
# ==========================================

# Create a popup dialog for adding a new enrollment
@st.dialog("Add New Enrollment")
def add_enrollment_dialog():

    # Retrieve available students from the database
    student_options = get_all_students()

    # Retrieve available courses from the database
    course_options = get_all_courses()

    # Check whether students and courses are available
    if not student_options or not course_options:
        st.warning(
            "Please add at least one student and one course first."
        )
        return

    # Display a dropdown to select a student
    selected_student = st.selectbox(
        "Select Student",
        student_options,
        format_func=lambda student: student[1]
    )

    # Display a dropdown to select a course
    selected_course = st.selectbox(
        "Select Course",
        course_options,
        format_func=lambda course: course[1]
    )


    # Ask whether the exam score is available
    score_entered = st.checkbox(
        "Exam score available?",
        value=False,
        key="add_score_available"
    )

    # Display the score input only when a score is available
    if score_entered:
        score = st.number_input(
            "Score",
            min_value=0,
            max_value=100,
            value=0,
            step=1,
            key="add_enrollment_score"
        )
    else:
        score = None

    # Calculate the grade automatically
    grade = calculate_grade(score)

    # Display the calculated grade or pending status
    if grade is None:
        st.info("Grade: Not Graded")
    else:
        st.info(f"Automatically calculated Grade: **{grade}**")


    # Create two columns for Save and Cancel buttons
    save_col, cancel_col = st.columns(2)

    # Display the Save button
    with save_col:
        if st.button(
            "Save",
            key="add_enrollment_save",
            width="stretch"
        ):

            # Get the selected student and course IDs
            student_id = selected_student[0]
            course_id = selected_course[0]

            # Insert the enrollment with the entered score
            result = add_enrollment(
                student_id,
                course_id,
                score
            )

            # Display the database operation result
            if result.startswith("Error:"):
                st.error(result)
            else:
                st.success(result)

            # Refresh the dashboard
            st.rerun()

    # Display the Cancel button
    with cancel_col:
        if st.button(
            "Cancel",
            key="add_enrollment_cancel",
            width="stretch"
        ):

            # Close the dialog
            st.rerun()














# Create a popup dialog for updating an existing enrollment
@st.dialog("Update Enrollment")
def update_enrollment_dialog(enrollment):

    # Display the selected student and course
    st.write(f"Student: **{enrollment[1]}**")
    st.write(f"Course: **{enrollment[3]}**")

    # Check whether an exam score already exists
    score_entered = st.checkbox(
        "Exam score available?",
        value=enrollment[5] is not None,
        key="update_score_available"
    )

    # Display the score input only when a score is available
    if score_entered:
        score = st.number_input(
            "Score",
            min_value=0,
            max_value=100,
            value=enrollment[5] if enrollment[5] is not None else 0,
            step=1,
            key="update_enrollment_score"
        )
    else:
        score = None

    # Calculate the grade automatically
    grade = calculate_grade(score)

    # Display the calculated grade or pending status
    if grade is None:
        st.info("Grade: Not Graded")
    else:
        st.info(f"Automatically calculated Grade: **{grade}**")

    # Create two columns for Save and Cancel buttons
    save_col, cancel_col = st.columns(2)

    # Display the Save button
    with save_col:
        if st.button("Save", key="update_enrollment_save", width="stretch"):

            # Update the enrollment using the entered score
            result = update_enrollment(
                enrollment[0],
                enrollment[2],
                score
            )

            # Display the operation result
            if result.startswith("Error:"):
                st.error(result)
            else:
                st.success(result)

            # Refresh the dashboard
            st.rerun()

    # Display the Cancel button
    with cancel_col:
        if st.button("Cancel", key="update_enrollment_cancel", width="stretch"):

            # Close the popup without updating
            st.rerun()












# Create a confirmation dialog before deleting an enrollment
@st.dialog("Delete Enrollment")
def delete_enrollment_dialog(enrollment):

    # Display the selected student and course
    st.write(f"Are you sure you want to delete this enrollment?")
    st.write(f"Student: **{enrollment[1]}**")
    st.write(f"Course: **{enrollment[3]}**")

    # Create two columns for Delete and Cancel buttons
    delete_col, cancel_col = st.columns(2)

    # Display the Delete button
    with delete_col:
        if st.button("Delete", key="delete_enrollment_confirm", type="primary", width="stretch"):

            # Delete the enrollment using Student ID and Course ID
            result = delete_enrollment(enrollment[0], enrollment[2])

            # Display the operation result
            st.success(result)

            # Refresh the dashboard
            st.rerun()

    # Display the Cancel button
    with cancel_col:
        if st.button("Cancel", key="delete_enrollment_cancel", width="stretch"):

            # Close the popup without deleting
            st.rerun()



















# ==========================================
# 7. COURSE POPUP FOR ADDING RECORDS
# ==========================================

# Create a popup dialog for adding a new course
@st.dialog("Add New Course")
def add_course_dialog():

    # Display the course name input field
    course_name = st.text_input("Course Name")

    # Retrieve available teachers from the database
    teacher_options = get_all_teachers()

    # Check whether teachers are available
    if teacher_options:

        # Display a dropdown to select a teacher
        selected_teacher = st.selectbox(
            "Select Teacher",
            teacher_options,
            format_func=lambda teacher: teacher[1]
        )

    else:
        # Display a warning when no teachers exist
        st.warning(
            "Please add a teacher before creating a course."
        )
        selected_teacher = None

    # Create two columns for Save and Cancel buttons
    save_col, cancel_col = st.columns(2)

    # Display the Save button
    with save_col:
        if st.button(
            "Save",
            key="add_course_save",
            width="stretch"
        ):

            # Check that the course name and teacher are selected
            if course_name.strip() and selected_teacher is not None:

                # Get the selected teacher's ID
                teacher_id = selected_teacher[0]

                # Insert the new course into the database
                result = add_course(course_name, teacher_id)

                # Display the database operation result
                st.success(result)

                # Refresh the dashboard
                st.rerun()

            else:
                # Display a warning when required fields are empty
                st.warning(
                    "Please enter a course name and select a teacher."
                )

    # Display the Cancel button
    with cancel_col:
        if st.button(
            "Cancel",
            key="add_course_cancel",
            width="stretch"
        ):

            # Close the dialog
            st.rerun()














# Create a popup dialog for updating an existing course
@st.dialog("Update Course")
def update_course_dialog(course):

    # Display the selected course's current name
    course_name = st.text_input(
        "Course Name",
        value=course[1]
    )

    # Retrieve available teachers from the database
    teacher_options = get_all_teachers()

    # Find the current teacher assigned to this course
    current_teacher_index = next(
        (i for i, teacher in enumerate(teacher_options)
        if teacher[1] == course[2]),
        0
    )

    # Display a dropdown with the current teacher selected
    selected_teacher = st.selectbox(
        "Select Teacher",
        teacher_options,
        index=current_teacher_index,
        format_func=lambda teacher: teacher[1]
    )

    # Create two columns for Save and Cancel buttons
    save_col, cancel_col = st.columns(2)

    # Display the Save button
    with save_col:
        if st.button("Save", key="update_course_save", width="stretch"):

            # Check that the course name is not empty
            if course_name.strip():

                # Update the course using its ID and selected teacher ID
                result = update_course(
                    course[0],
                    course_name,
                    selected_teacher[0]
                )

                # Display the database operation result
                st.success(result)

                # Refresh the dashboard
                st.rerun()

            else:
                # Display a warning when the course name is empty
                st.warning("Please enter a course name.")

    # Display the Cancel button
    with cancel_col:
        if st.button("Cancel", key="update_course_cancel", width="stretch"):

            # Close the dialog without updating
            st.rerun()
















# Create a confirmation dialog before deleting a course
@st.dialog("Delete Course")
def delete_course_dialog(course):

    # Show the selected course's name
    st.write(f"Are you sure you want to delete **{course[1]}**?")

    # Create two columns for Delete and Cancel buttons
    col1, col2 = st.columns(2)

    # Display the Delete button
    with col1:
        if st.button("Delete", key="delete_course_confirm", type="primary", width="stretch"):

            # Delete the selected course using its ID
            result = delete_course(course[0])

            # Refresh the dashboard after successful deletion
            if result == "Course deleted successfully!":
                st.success(result)
                st.rerun()

            # Keep the dialog open if deletion fails
            else:
                st.error(result)

    # Display the Cancel button
    with col2:
        if st.button("Cancel", key="delete_course_cancel", width="stretch"):

            # Close the dialog without deleting
            st.rerun()



















# -------------------------------------------------

# Display the unified Activity Log page
def display_log_records():

    # Display the page title
    st.markdown("## Activity Log Records")

    # Display a short description
    st.write("History of database operations across all tables.")

    # Retrieve activity records from the database
    logs = get_all_logs()

    # Check whether activity records exist
    if logs:

        # Define the table column names
        columns = [
            "Log ID",
            "Table",
            "Operation",
            "Record",
            "Details",
            "Date & Time"
        ]

        # Convert database records into a DataFrame
        log_df = pd.DataFrame(logs, columns=columns)

        # Display all activity records in one table
        st.dataframe(
            log_df,
            hide_index=True,
            width="stretch"
        )

    else:

        # Display a message when no records exist
        st.info("No activity records found.")















# ==========================================
# 8. NAVIGATION BAR
# ==========================================




# Set the default page
if "current_page" not in st.session_state:
    st.session_state["current_page"] = "Dashboard"




# Create the horizontal navbar container
with st.container(key="navbar"):

    # Create three columns for the logo and navigation buttons
    logo_col, dashboard_col, logs_col = st.columns([5, 1, 1])

    # Display the application logo and title
    with logo_col:
        st.markdown(
            '<div class="navbar-title">'
            '🎓 Student Management System'
            '</div>',
            unsafe_allow_html=True
        )

    # Check which page is currently active
    dashboard_active = st.session_state["current_page"] == "Dashboard"
    logs_active = st.session_state["current_page"] == "Log Records"

    # Display the Dashboard navigation button
    with dashboard_col:
        if st.button(
            "Dashboard",
            width="stretch",
            type="primary" if dashboard_active else "secondary"
        ):
            st.session_state["current_page"] = "Dashboard"
            st.rerun()

    # Display the Log Records navigation button
    with logs_col:
        if st.button(
            "Log Records",
            width="stretch",
            type="primary" if logs_active else "secondary"
        ):
            st.session_state["current_page"] = "Log Records"
            st.rerun()



# Display the Log Records page when selected
if st.session_state["current_page"] == "Log Records":

    # Show the activity log records
    display_log_records()

    # Stop here so the Dashboard does not appear below
    st.stop()


# ==========================================
# 9. DASHBOARD HEADING
# ==========================================

# Display the main dashboard heading
st.markdown(
    '<div class="dashboard-heading">Dashboard Overview</div>',
    unsafe_allow_html=True
)

# Display a short description below the heading
st.markdown(
    '<div class="dashboard-subtitle">'
    'Manage students, teachers, courses and enrollments.'
    '</div>',
    unsafe_allow_html=True
)






# ==========================================
# 10. RETRIEVE DATABASE RECORDS
# ==========================================

# Retrieve records from the database
students = get_all_students()
courses = get_all_courses()
teachers = get_all_teachers()
enrollments = get_all_enrollments()

# Count the records in each table
student_count = len(students)
course_count = len(courses)
teacher_count = len(teachers)
enrollment_count = len(enrollments)


# ==========================================
# 11. SUMMARY CARDS
# ==========================================

# Create four columns for the summary cards
col1, col2, col3, col4 = st.columns(4)


# Display the Students summary card
with col1:
    st.markdown(
        f"""
        <div class="summary-card students-card">
            <div class="card-title">👨‍🎓 Students</div>
            <div class="card-number">{student_count}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


# Display the Courses summary card
with col2:
    st.markdown(
        f"""
        <div class="summary-card courses-card">
            <div class="card-title">📚 Courses</div>
            <div class="card-number">{course_count}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


# Display the Teachers summary card
with col3:
    st.markdown(
        f"""
        <div class="summary-card teachers-card">
            <div class="card-title">👨‍🏫 Teachers</div>
            <div class="card-number">{teacher_count}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


# Display the Enrollments summary card
with col4:
    st.markdown(
        f"""
        <div class="summary-card enrollments-card">
            <div class="card-title">📝 Enrollments</div>
            <div class="card-number">{enrollment_count}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


# ==========================================
# 12. MAIN DASHBOARD CONTENT
# ==========================================

# Create one full-width container for the dashboard
# (Quick Actions right column has been removed)
main_col = st.container()


# ==========================================
# 13. DATABASE MANAGEMENT PANEL
# ==========================================

# Create the Database Management panel in the left column
with main_col:

    # Add a bordered container for the complete database section
    with st.container(border=True):

        # Display the panel heading
        st.markdown(
            '<div class="section-title">'
            '📊 Database Management'
            '</div>',
            unsafe_allow_html=True
        )

        # Create three bottom-aligned columns for the toolbar
        table_col, search_col, add_col = st.columns(
            [2, 3, 1],
            vertical_alignment="bottom"
)

        # Display the table selection dropdown
        with table_col:
            selected_table = st.selectbox(
                "Select Table",
                ["Students", "Teachers", "Courses", "Enrollments"]
            )

        # Display the search input without a duplicate label
        with search_col:
            search_text = st.text_input(
                "Search",
                placeholder="Search records...",
                label_visibility="collapsed"
            )

        # Display the Add New button inside the panel
        with add_col:
            st.write("")
            st.write("")

            # Display the green Add New button
            if st.button("+ Add New", width="stretch", type="primary"):

                # Open the Student popup
                if selected_table == "Students":
                    add_student_dialog()

                # Open the Teacher popup
                elif selected_table == "Teachers":
                    add_teacher_dialog()

                # Open the Course popup
                elif selected_table == "Courses":
                    add_course_dialog()

                # Open the Enrollment popup
                elif selected_table == "Enrollments":
                    add_enrollment_dialog()

        # Add some space before the table
        st.write("")

        # ==========================================
        # 14. SEARCH AND FILTER RECORDS
        # ==========================================

        # Filter records based on the search input
        if search_text:

            # Convert the search text to lowercase
            search_query = search_text.lower()

            # Search the selected table
            if selected_table == "Students":

                # Search across all student columns
                filtered_data = [
                    row for row in students
                    if any(
                        search_query in str(value).lower()
                        for value in row
                    )
                ]

            elif selected_table == "Teachers":

                # Search across all teacher columns
                filtered_data = [
                    row for row in teachers
                    if any(
                        search_query in str(value).lower()
                        for value in row
                    )
                ]

            elif selected_table == "Courses":

                # Search across all course columns
                filtered_data = [
                    row for row in courses
                    if any(
                        search_query in str(value).lower()
                        for value in row
                    )
                ]

            elif selected_table == "Enrollments":

                # Search across all enrollment columns
                filtered_data = [
                    row for row in enrollments
                    if any(
                        search_query in str(value).lower()
                        for value in row
                    )
                ]

        else:

            # Display all records when the search box is empty
            if selected_table == "Students":
                filtered_data = students

            elif selected_table == "Teachers":
                filtered_data = teachers

            elif selected_table == "Courses":
                filtered_data = courses

            elif selected_table == "Enrollments":
                filtered_data = enrollments








        # ==========================================
        # 15. DOWNLOAD SELECTED TABLE AS CSV
        # ==========================================

        # Define the column headings for each database table
        csv_columns = {
            "Students": [
                "Student ID",
                "Student Name",
                "Student Email"
            ],
            "Teachers": [
                "Teacher ID",
                "Teacher Name",
                "Department"
            ],
            "Courses": [
                "Course ID",
                "Course Name",
                "Teacher Name"
            ],
            "Enrollments": [
                "Student ID",
                "Student Name",
                "Course ID",
                "Course Name",
                "Grade",
                "Score"
            ]
        }

        # Convert the currently filtered records into a DataFrame
        csv_df = pd.DataFrame(
            filtered_data,
            columns=csv_columns[selected_table]
        )

        # Convert the DataFrame into CSV format
        csv_data = csv_df.to_csv(
            index=False,
            encoding="utf-8-sig"
        )

        # Create a filename based on the selected table
        csv_filename = f"{selected_table.lower()}.csv"

        # Display the CSV download button
        st.download_button(
            label="⬇️ Download CSV",
            data=csv_data,
            file_name=csv_filename,
            mime="text/csv",
            disabled=not filtered_data
        )
















        # ==========================================
        # 15. DISPLAY THE SELECTED DATABASE TABLE
        # ==========================================


        # Display the Students table
        if selected_table == "Students":

            # Display the column headings
            header_cols = st.columns([1.2, 2, 2.8, 1.8])

            # Set the table column names
            header_cols[0].markdown("**Student ID**")
            header_cols[1].markdown("**Student Name**")
            header_cols[2].markdown("**Student Email**")
            header_cols[3].markdown("**Actions**")

            # Display each student record with its action buttons
            for student in filtered_data:

                # Create vertically centered columns for each row
                row_cols = st.columns(
                    [1.2, 2, 2.8, 1.8],
                    vertical_alignment="center"
                )

                # Display the Student ID with consistent body text styling
                row_cols[0].text(str(student[0]))

                # Display the student name
                row_cols[1].write(student[1])

                # Display the student email
                row_cols[2].write(student[2])

                # Create Update and Delete buttons
                with row_cols[3]:
                    update_btn, delete_btn = st.columns(2)

                    # Open the Update Student popup
                    with update_btn:
                        if st.button("Update", key=f"update_student_{student[0]}"):
                            update_student_dialog(student)

                    # Open the Delete Student confirmation popup
                    with delete_btn:
                        if st.button("Delete", key=f"delete_student_{student[0]}"):
                            delete_student_dialog(student)

                # Add a subtle horizontal divider between records
                st.divider()




        # Display the Teachers table
        elif selected_table == "Teachers":

            # Display the column headings
            header_cols = st.columns([1.2, 2, 2.8, 1.8])

            # Set the table column names
            header_cols[0].markdown("**Teacher ID**")
            header_cols[1].markdown("**Teacher Name**")
            header_cols[2].markdown("**Department**")
            header_cols[3].markdown("**Actions**")

            # Display each teacher record with action buttons
            for teacher in filtered_data:

                # Create vertically centered columns for each row
                row_cols = st.columns(
                    [1.2, 2, 2.8, 1.8],
                    vertical_alignment="center"
                )

                # Display the Teacher ID with consistent text styling
                row_cols[0].text(str(teacher[0]))

                # Display the teacher name
                row_cols[1].write(teacher[1])

                # Display the department
                row_cols[2].write(teacher[2])

                # Create Update and Delete buttons
                with row_cols[3]:
                    update_btn, delete_btn = st.columns(2)

                    # Open the Update Teacher popup
                    with update_btn:
                        if st.button("Update", key=f"update_teacher_{teacher[0]}"):
                            update_teacher_dialog(teacher)

                    # Open the Delete Teacher confirmation popup
                    with delete_btn:
                        if st.button("Delete", key=f"delete_teacher_{teacher[0]}"):
                            delete_teacher_dialog(teacher)

                # Add a subtle horizontal divider between records
                st.divider()






        # Display the Courses table
        elif selected_table == "Courses":

            # Display the column headings
            header_cols = st.columns([1.2, 2, 2.8, 1.8])

            # Set the table column names
            header_cols[0].markdown("**Course ID**")
            header_cols[1].markdown("**Course Name**")
            header_cols[2].markdown("**Teacher Name**")
            header_cols[3].markdown("**Actions**")

            # Display each course record with action buttons
            for course in filtered_data:

                # Create vertically centered columns for each row
                row_cols = st.columns(
                    [1.2, 2, 2.8, 1.8],
                    vertical_alignment="center"
                )

                # Display the Course ID with consistent text styling
                row_cols[0].text(str(course[0]))

                # Display the course name
                row_cols[1].write(course[1])

                # Display the teacher name
                row_cols[2].write(course[2])

                # Create Update and Delete buttons
                with row_cols[3]:
                    update_btn, delete_btn = st.columns(2)

                    # Open the Update Course popup
                    with update_btn:
                        if st.button("Update", key=f"update_course_{course[0]}"):
                            update_course_dialog(course)

                    # Open the Delete Course confirmation popup
                    with delete_btn:
                        if st.button("Delete", key=f"delete_course_{course[0]}"):
                            delete_course_dialog(course)

                # Add a subtle horizontal divider between records
                st.divider()








        # Display the Enrollments table
        elif selected_table == "Enrollments":

            # Define consistent column widths
            column_widths = [1.2, 2, 2.2, 0.8, 0.8, 1.8]

            # Display the table headings
            header_cols = st.columns(column_widths)

            # Set the table column names
            header_cols[0].markdown("**Student ID**")
            header_cols[1].markdown("**Student Name**")
            header_cols[2].markdown("**Course Name**")
            header_cols[3].markdown("**Grade**")
            header_cols[4].markdown("**Score**")
            header_cols[5].markdown("**Actions**")

            # Display each enrollment record
            for enrollment in filtered_data:

                # Create vertically centered columns for each row
                row_cols = st.columns(
                    column_widths,
                    vertical_alignment="center"
                )

                # Display the Student ID
                row_cols[0].text(str(enrollment[0]))

                # Display the student name
                row_cols[1].write(enrollment[1])

                # Display the course name
                row_cols[2].write(enrollment[3])

                # Display the grade
                row_cols[3].write(enrollment[4] or "-")

                # Display the exam score
                row_cols[4].write(
                    enrollment[5] if enrollment[5] is not None else "-"
                )

                # Create Update and Delete buttons
                with row_cols[5]:
                    update_btn, delete_btn = st.columns(2)

                    # Open the Update Enrollment popup
                    with update_btn:
                        if st.button(
                            "Update",
                            key=f"update_enrollment_{enrollment[0]}_{enrollment[2]}"
                        ):
                            update_enrollment_dialog(enrollment)

                    # Open the Delete Enrollment popup
                    with delete_btn:
                        if st.button(
                            "Delete",
                            key=f"delete_enrollment_{enrollment[0]}_{enrollment[2]}"
                        ):
                            delete_enrollment_dialog(enrollment)

                # Add a subtle horizontal divider between records
                st.divider()