
-- =====================================================
-- STUDENT TRIGGERS
-- =====================================================

-- Record a new student
CREATE TRIGGER IF NOT EXISTS activity_students_insert
AFTER INSERT ON Students
BEGIN
    INSERT INTO Activity_Log
    (TableName, RecordID, RecordName, Action, Details, LogDate)
    VALUES
    ( 'Students', NEW.StudentID, NEW.StudentName,
      'INSERT', 'New student added', datetime('now') );
END;


-- Record student updates
CREATE TRIGGER IF NOT EXISTS activity_students_update
AFTER UPDATE ON Students
BEGIN
    INSERT INTO Activity_Log
    (TableName, RecordID, RecordName, Action, Details, LogDate)
    VALUES
    (
        'Students', NEW.StudentID, NEW.StudentName, 'UPDATE',
        rtrim(
            CASE WHEN OLD.StudentName IS NOT NEW.StudentName
                THEN 'Name changed from ' || OLD.StudentName ||
                     ' to ' || NEW.StudentName || '; ' ELSE '' END ||
            CASE WHEN OLD.StudentEmail IS NOT NEW.StudentEmail
                THEN 'Email changed from ' || OLD.StudentEmail ||
                     ' to ' || NEW.StudentEmail || '; ' ELSE '' END,
            '; '
        ),
        datetime('now')
    );
END;


-- Record student deletions
CREATE TRIGGER IF NOT EXISTS activity_students_delete
AFTER DELETE ON Students
BEGIN
    INSERT INTO Activity_Log
    (TableName, RecordID, RecordName, Action, Details, LogDate)
    VALUES
    ('Students', OLD.StudentID, OLD.StudentName,
     'DELETE', 'Student deleted', datetime('now'));
END;


-- =====================================================
-- TEACHER TRIGGERS
-- =====================================================

-- Record a new teacher
CREATE TRIGGER IF NOT EXISTS activity_teachers_insert
AFTER INSERT ON Teachers
BEGIN
    INSERT INTO Activity_Log
    (TableName, RecordID, RecordName, Action, Details, LogDate)
    VALUES
    ('Teachers', NEW.TeacherID, NEW.TeacherName,
     'INSERT', 'New teacher added', datetime('now'));
END;


-- Record teacher updates
CREATE TRIGGER IF NOT EXISTS activity_teachers_update
AFTER UPDATE ON Teachers
BEGIN
    INSERT INTO Activity_Log
    (TableName, RecordID, RecordName, Action, Details, LogDate)
    VALUES
    (
        'Teachers', NEW.TeacherID, NEW.TeacherName, 'UPDATE',
        rtrim(
            CASE WHEN OLD.TeacherName IS NOT NEW.TeacherName
                THEN 'Name changed from ' || OLD.TeacherName ||
                     ' to ' || NEW.TeacherName || '; ' ELSE '' END ||
            CASE WHEN OLD.Department IS NOT NEW.Department
                THEN 'Department changed from ' || OLD.Department ||
                     ' to ' || NEW.Department || '; ' ELSE '' END,
            '; '
        ),
        datetime('now')
    );
END;


-- Record teacher deletions
CREATE TRIGGER IF NOT EXISTS activity_teachers_delete
AFTER DELETE ON Teachers
BEGIN
    INSERT INTO Activity_Log
    (TableName, RecordID, RecordName, Action, Details, LogDate)
    VALUES
    ('Teachers', OLD.TeacherID, OLD.TeacherName,
     'DELETE', 'Teacher deleted', datetime('now'));
END;


-- =====================================================
-- COURSE TRIGGERS (Courses_3NF)
-- =====================================================

-- Record a new course
CREATE TRIGGER IF NOT EXISTS activity_courses_insert
AFTER INSERT ON Courses_3NF
BEGIN
    INSERT INTO Activity_Log
    (TableName, RecordID, RecordName, Action, Details, LogDate)
    VALUES
    ('Courses_3NF', NEW.CourseID, NEW.CourseName,
     'INSERT', 'New course added', datetime('now'));
END;


-- Record course updates
CREATE TRIGGER IF NOT EXISTS activity_courses_update
AFTER UPDATE ON Courses_3NF
BEGIN
    INSERT INTO Activity_Log
    (TableName, RecordID, RecordName, Action, Details, LogDate)
    VALUES
    (
        'Courses_3NF', NEW.CourseID, NEW.CourseName, 'UPDATE',
        rtrim(
            CASE WHEN OLD.CourseName IS NOT NEW.CourseName
                THEN 'CourseName changed from ' || OLD.CourseName ||
                     ' to ' || NEW.CourseName || '; ' ELSE '' END ||
            CASE WHEN OLD.TeacherID IS NOT NEW.TeacherID
                THEN 'TeacherID changed from ' || OLD.TeacherID ||
                     ' to ' || NEW.TeacherID || '; ' ELSE '' END,
            '; '
        ),
        datetime('now')
    );
END;


-- Record course deletions
CREATE TRIGGER IF NOT EXISTS activity_courses_delete
AFTER DELETE ON Courses_3NF
BEGIN
    INSERT INTO Activity_Log
    (TableName, RecordID, RecordName, Action, Details, LogDate)
    VALUES
    ('Courses_3NF', OLD.CourseID, OLD.CourseName,
     'DELETE', 'Course deleted', datetime('now'));
END;


-- =====================================================
-- ENROLLMENT TRIGGERS
-- =====================================================

-- Record a new enrollment
CREATE TRIGGER IF NOT EXISTS activity_enrollments_insert
AFTER INSERT ON Enrollments
BEGIN
    INSERT INTO Activity_Log
    (TableName, RecordID, RecordName, Action, Details, LogDate)
    VALUES
    (
        'Enrollments', NEW.StudentID,
        'Student ' || NEW.StudentID || ' - Course ' || NEW.CourseID,
        'INSERT', 'New enrollment added', datetime('now')
    );
END;


-- Record enrollment updates
CREATE TRIGGER IF NOT EXISTS activity_enrollments_update
AFTER UPDATE ON Enrollments
BEGIN
    INSERT INTO Activity_Log
    (TableName, RecordID, RecordName, Action, Details, LogDate)
    VALUES
    (
        'Enrollments', NEW.StudentID,
        'Student ' || NEW.StudentID || ' - Course ' || NEW.CourseID,
        'UPDATE',
        rtrim(
            CASE WHEN OLD.Grade IS NOT NEW.Grade
                THEN 'Grade changed from ' ||
                     COALESCE(OLD.Grade, 'NULL') || ' to ' ||
                     COALESCE(NEW.Grade, 'NULL') || '; ' ELSE '' END ||
            CASE WHEN OLD.Score IS NOT NEW.Score
                THEN 'Score changed from ' ||
                     COALESCE(CAST(OLD.Score AS TEXT), 'NULL') ||
                     ' to ' ||
                     COALESCE(CAST(NEW.Score AS TEXT), 'NULL') ||
                     '; ' ELSE '' END,
            '; '
        ),
        datetime('now')
    );
END;


-- Record enrollment deletions
CREATE TRIGGER IF NOT EXISTS activity_enrollments_delete
AFTER DELETE ON Enrollments
BEGIN
    INSERT INTO Activity_Log
    (TableName, RecordID, RecordName, Action, Details, LogDate)
    VALUES
    (
        'Enrollments', OLD.StudentID,
        'Student ' || OLD.StudentID || ' - Course ' || OLD.CourseID,
        'DELETE', 'Enrollment deleted', datetime('now')
    );
END;
