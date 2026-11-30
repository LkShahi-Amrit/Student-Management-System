# Student Management System

A beginner-friendly Student Management System built with Python, Streamlit, and SQLite.

This project is designed to manage students, teachers, courses, and enrollments through a simple dashboard interface.

The application uses a modular structure to keep the database operations, application logic, user interface, and styling separate.

## Technologies Used

- **Python** – Application logic
- **Streamlit** – User interface
- **SQLite** – Database management
- **SQL** – Database operations
- **HTML** – UI structure where needed
- **CSS** – Custom styling
- **JavaScript** – Additional frontend functionality where needed

## Project Structure

```text
sqlite/
│
├── app.py
│
├── database/
│   └── connection.py
│
├── modules/
│   ├── students.py
│   ├── teachers.py
│   ├── courses.py
│   ├── enrollments.py
│   └── logs.py
│
├── components/
│   ├── navbar.py
│   ├── summary_cards.py
│   ├── data_table.py
│   └── quick_actions.py
│
├── pages/
│   ├── dashboard.py
│   └── log_records.py
│
├── static/
│   ├── css/
│   │   └── style.css
│   ├── js/
│   │   └── script.js
│   └── images/
│
├── school.db
├── requirements.txt
└── README.md
```

## Main Features

- Dashboard with summary cards
- Student management
- Teacher management
- Course management
- Enrollment management
- Add, view, update, and delete records
- Search and filter records
- Database activity logs
- Responsive dashboard design

## Database Tables

The application uses SQLite to manage the following data:

1. Students
2. Teachers
3. Courses
4. Enrollments
5. Student Logs

## Development Roadmap

- [ ] Project setup and organization
- [ ] Database connection
- [ ] Dashboard interface
- [ ] Summary cards
- [ ] Database management tables
- [ ] CRUD operations
- [ ] Search and filtering
- [ ] Database triggers and activity logs
- [ ] Application integration
- [ ] Testing and improvements

## Running the Application

Activate the Python virtual environment and install the required dependencies.

```powershell
pip install -r requirements.txt
```

Run the Streamlit application:

```powershell
streamlit run app.py
```

## Learning Objectives

This project is developed as a step-by-step learning exercise.

The main objectives are:

- Understand how Python applications are structured.
- Learn how Streamlit builds interactive interfaces.
- Practice SQLite database connectivity.
- Implement SQL CRUD operations.
- Understand Python modules and reusable components.
- Learn how database triggers maintain activity logs.
- Understand how different application layers communicate.

---

**Project Status:** In Development