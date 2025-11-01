import sqlite3

# --- DATABASE SETUP ---

def setup_database():
    """Connects to the database and creates the students table if it doesn't exist."""
    # Connect to the SQLite database (it will be created if it doesn't exist)
    conn = sqlite3.connect('student.db')
    cursor = conn.cursor()

    # Create the students table with the defined schema
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY,
            first_name TEXT NOT NULL,
            last_name TEXT NOT NULL,
            major TEXT,
            enrollment_year INTEGER,
            gpa REAL
        )
    ''')
    conn.commit()
    return conn, cursor

# --- CRUD FUNCTIONS ---

def add_student(cursor, conn):
    """(Create) Adds a new student to the database."""
    print("\n--- Add New Student ---")
    first_name = input("Enter first name: ")
    last_name = input("Enter last name: ")
    major = input("Enter major: ")
    try:
        enrollment_year = int(input("Enter enrollment year: "))
        gpa = float(input("Enter GPA: "))
    except ValueError:
        print("Invalid input for year or GPA. Please enter numbers.")
        return

    # The '?' are placeholders to prevent SQL injection attacks
    cursor.execute('''
        INSERT INTO students (first_name, last_name, major, enrollment_year, gpa)
        VALUES (?, ?, ?, ?, ?)
    ''', (first_name, last_name, major, enrollment_year, gpa))
    conn.commit()
    print(f"Successfully added {first_name} {last_name} to the system.")

def view_all_students(cursor):
    """(Read) Views all students in the database."""
    print("\n--- All Students ---")
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    if not students:
        print("No students found in the system.")
        return

    # Print a header
    print(f"{'ID':<5}{'First Name':<15}{'Last Name':<15}{'Major':<20}{'Year':<10}{'GPA':<5}")
    print("-" * 70)

    for student in students:
        print(f"{student[0]:<5}{student[1]:<15}{student[2]:<15}{student[3]:<20}{student[4]:<10}{student[5]:<5.2f}")

def search_student_by_lastname(cursor):
    """(Read) Searches for students by last name."""
    print("\n--- Search by Last Name ---")
    last_name = input("Enter the last name to search for: ")
    
    # Using the LIKE operator for partial matches (e.g., 'Smith' matches 'Smith' and 'Smithson')
    cursor.execute("SELECT * FROM students WHERE last_name LIKE ?", ('%' + last_name + '%',))
    students = cursor.fetchall()
    
    if not students:
        print(f"No students found with the last name '{last_name}'.")
        return

    print(f"{'ID':<5}{'First Name':<15}{'Last Name':<15}{'Major':<20}{'Year':<10}{'GPA':<5}")
    print("-" * 70)
    for student in students:
        print(f"{student[0]:<5}{student[1]:<15}{student[2]:<15}{student[3]:<20}{student[4]:<10}{student[5]:<5.2f}")


def update_student_gpa(cursor, conn):
    """(Update) Updates the GPA for a specific student."""
    print("\n--- Update Student GPA ---")
    try:
        student_id = int(input("Enter the ID of the student to update: "))
        new_gpa = float(input(f"Enter the new GPA for student ID {student_id}: "))
    except ValueError:
        print("Invalid input. Please enter numbers for ID and GPA.")
        return

    cursor.execute("UPDATE students SET gpa = ? WHERE id = ?", (new_gpa, student_id))
    
    # cursor.rowcount tells you how many rows were affected. If 0, the ID didn't exist.
    if cursor.rowcount == 0:
        print(f"Error: No student found with ID {student_id}.")
    else:
        conn.commit()
        print(f"Successfully updated GPA for student ID {student_id}.")


def delete_student(cursor, conn):
    """(Delete) Deletes a student from the database."""
    print("\n--- Delete Student ---")
    try:
        student_id = int(input("Enter the ID of the student to delete: "))
    except ValueError:
        print("Invalid ID. Please enter a number.")
        return

    cursor.execute("DELETE FROM students WHERE id = ?", (student_id,))

    if cursor.rowcount == 0:
        print(f"Error: No student found with ID {student_id}.")
    else:
        conn.commit()
        print(f"Successfully deleted student with ID {student_id}.")

# --- MAIN APPLICATION LOOP ---

def main():
    conn, cursor = setup_database()
    
    while True:
        print("\n===== Student Management System =====")
        print("1. Add a new student")
        print("2. View all students")
        print("3. Search for a student by last name")
        print("4. Update a student's GPA")
        print("5. Delete a student")
        print("6. Exit")
        
        choice = input("Enter your choice (1-6): ")
        
        if choice == '1':
            add_student(cursor, conn)
        elif choice == '2':
            view_all_students(cursor)
        elif choice == '3':
            search_student_by_lastname(cursor)
        elif choice == '4':
            update_student_gpa(cursor, conn)
        elif choice == '5':
            delete_student(cursor, conn)
        elif choice == '6':
            print("Exiting the system. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 6.")

    # Close the database connection when the program ends
    conn.close()

# Run the main application
if __name__ == "__main__":
    main()