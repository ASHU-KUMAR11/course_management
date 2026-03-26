import sqlite3
import time

def add_courses():
    try:
        conn = sqlite3.connect('cms.db', timeout=30)
        cursor = conn.cursor()
        
        # Verify instructor exists
        cursor.execute("SELECT user_id FROM Users WHERE username='admin'")
        admin_id = cursor.fetchone()
        if not admin_id:
            print("Error: admin user not found")
            return
        admin_id = admin_id[0]

        courses = [
            ('CS101', 'Intro to Python', 'Learn Python from scratch.', 3, admin_id, '2026-04-01', '2026-06-01', 'Computer Science', 30, 'Active'),
            ('IT202', 'Web Development', 'HTML, CSS, and JS basics.', 4, admin_id, '2026-04-15', '2026-07-15', 'Information Technology', 25, 'Active'),
            ('DS303', 'Data Science 101', 'Data analysis and visualization.', 4, admin_id, '2026-05-01', '2026-08-01', 'Data Science', 20, 'Active')
        ]

        print("Adding courses to database...")
        for c in courses:
            cursor.execute("""
                INSERT OR IGNORE INTO Courses (course_code, course_name, description, credits, instructor_id, start_date, end_date, department, max_students, status)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, c)
        
        conn.commit()
        print("Courses added successfully!")
        
        cursor.execute("SELECT course_code, course_name FROM Courses")
        all_courses = cursor.fetchall()
        print(f"Current courses: {len(all_courses)}")
        for row in all_courses:
            print(f"- {row[0]}: {row[1]}")
            
        conn.close()
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    add_courses()
