import sqlite3

DATABASE_NAME = 'cms.db'

sql_commands = """
CREATE TABLE IF NOT EXISTS Users (
    user_id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    email TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    role TEXT CHECK(role IN ('Admin', 'Instructor', 'Student')) DEFAULT 'Student',
    phone TEXT,
    is_active INTEGER DEFAULT 1,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS Courses (
    course_id INTEGER PRIMARY KEY AUTOINCREMENT,
    course_code TEXT UNIQUE NOT NULL,
    course_name TEXT NOT NULL,
    description TEXT,
    credits INTEGER,
    instructor_id INTEGER,
    start_date DATE,
    end_date DATE,
    department TEXT,
    max_students INTEGER,
    status TEXT CHECK(status IN ('Active', 'Inactive')) DEFAULT 'Active',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (instructor_id) REFERENCES Users(user_id)
);

CREATE TABLE IF NOT EXISTS Enrollments (
    enrollment_id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER,
    course_id INTEGER,
    enrollment_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    status TEXT CHECK(status IN ('Enrolled', 'Completed', 'Dropped')) DEFAULT 'Enrolled',
    grade TEXT,
    UNIQUE(student_id, course_id),
    FOREIGN KEY (student_id) REFERENCES Users(user_id),
    FOREIGN KEY (course_id) REFERENCES Courses(course_id)
);

CREATE TABLE IF NOT EXISTS Assignments (
    assignment_id INTEGER PRIMARY KEY AUTOINCREMENT,
    course_id INTEGER,
    title TEXT NOT NULL,
    description TEXT,
    due_date DATETIME,
    max_points INTEGER,
    assignment_type TEXT,
    is_published INTEGER DEFAULT 1,
    FOREIGN KEY (course_id) REFERENCES Courses(course_id)
);
"""

from werkzeug.security import generate_password_hash

def setup():
    try:
        conn = sqlite3.connect(DATABASE_NAME)
        cursor = conn.cursor()
        
        print(f"Creating SQLite database: {DATABASE_NAME}")
        # Split commands by semicolon and execute
        for command in sql_commands.split(';'):
            if command.strip():
                try:
                    cursor.execute(command)
                except Exception as e:
                    print(f"Skipping command: {e}")
        
        # Add default admin user
        admin_username = 'admin'
        admin_email = 'admin@example.com'
        admin_password = generate_password_hash('admin')
        admin_role = 'Admin'

        print(f"Adding default admin: {admin_username}")
        cursor.execute("""
            INSERT OR IGNORE INTO Users (username, email, password, role)
            VALUES (?, ?, ?, ?)
        """, (admin_username, admin_email, admin_password, admin_role))
        
        conn.commit()
        print("Database setup successfully!")
        cursor.close()
        conn.close()
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    setup()
