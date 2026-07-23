"""
main.py
-------
Entry point of the Student Management System.

Purpose:
    Displays the console menu, collects user input, validates it,
    and delegates work to database.py (for persistence) and
    student.py (for the OOP data model).

Run this file to start the application:
    python main.py
"""

from database import connect_database, execute_query, fetch_data, student_id_exists
from student import Student
import validation


# ----------------------------------------------------------------------
# Utility / display helpers
# ----------------------------------------------------------------------
def print_header(title):
    """
    Print a consistent, professional section header to the console.

    Parameters:
        title (str): The heading text to display.

    Returns:
        None
    """
    print("\n" + "=" * 60)
    print(title.center(60))
    print("=" * 60)


def print_menu():
    """
    Display the main menu of the Student Management System.

    Parameters:
        None

    Returns:
        None
    """
    print_header("STUDENT MANAGEMENT SYSTEM")
    print("""
 1. Add Student
 2. View All Students
 3. Search Student
 4. Update Student
 5. Delete Student
 6. Count Students
 7. Sort Students by CGPA
 8. Sort Students by Name
 9. Exit
""")
    print("=" * 60)


def get_valid_input(prompt, validator_func):
    """
    Repeatedly prompt the user until they enter a value that passes
    the given validator function.

    Parameters:
        prompt (str): The text shown to the user when asking for input.
        validator_func (callable): A function from validation.py that
                                    returns (bool, str).

    Returns:
        str: The validated, raw string input from the user.
    """
    while True:
        value = input(prompt).strip()
        is_valid, message = validator_func(value)
        if is_valid:
            return value
        print(f" Invalid input: {message}")


# ----------------------------------------------------------------------
# Feature 1: Add Student
# ----------------------------------------------------------------------
def add_student():
    """
    Collect student details from the user, validate them, and insert
    a new record into the database.

    Parameters:
        None

    Returns:
        None
    """
    print_header("ADD NEW STUDENT")
    try:
        student_id = get_valid_input("Enter Student ID: ", validation.validate_student_id)
        student_id = int(student_id)

        if student_id_exists(student_id):
            print(f" Error: Student ID {student_id} already exists. Please use a unique ID.")
            return

        name = get_valid_input("Enter Name: ", validation.validate_name)
        age = get_valid_input("Enter Age (17-30): ", validation.validate_age)
        gender = get_valid_input("Enter Gender (Male/Female/Other): ", validation.validate_gender)
        department = get_valid_input("Enter Department: ", validation.validate_department)
        year = get_valid_input("Enter Year (1-5): ", validation.validate_year)
        phone = get_valid_input("Enter Phone (10 digits): ", validation.validate_phone)
        email = get_valid_input("Enter Email: ", validation.validate_email)
        cgpa = get_valid_input("Enter CGPA (0-10): ", validation.validate_cgpa)

        new_student = Student(student_id, name, age, gender, department,
                               year, phone, email, cgpa)

        query = """
            INSERT INTO students
                (student_id, name, age, gender, department, year, phone, email, cgpa)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        success = execute_query(query, new_student.to_tuple())

        if success:
            print(f"\n Student '{new_student.name}' added successfully!")
        else:
            print("\n Failed to add student. Please try again.")

    except KeyboardInterrupt:
        print("\n Operation cancelled by user.")
    except Exception as e:
        print(f"\n Unexpected error while adding student: {e}")


# ----------------------------------------------------------------------
# Feature 2: View All Students
# ----------------------------------------------------------------------
def view_students():
    """
    Fetch and display all student records in a formatted table.

    Parameters:
        None

    Returns:
        None
    """
    print_header("ALL STUDENTS")
    try:
        query = "SELECT student_id, name, department, cgpa FROM students ORDER BY student_id"
        rows = fetch_data(query)

        if rows is None:
            print(" Could not retrieve student data (database error).")
            return

        if not rows:
            print(" No students found in the database.")
            return

        print(f"{'ID':<6}{'Name':<20}{'Department':<15}{'CGPA':<6}")
        print("-" * 47)
        for row in rows:
            student_id, name, department, cgpa = row
            print(f"{student_id:<6}{name:<20}{department:<15}{float(cgpa):<6.2f}")

    except Exception as e:
        print(f" Unexpected error while viewing students: {e}")


# ----------------------------------------------------------------------
# Feature 3: Search Student
# ----------------------------------------------------------------------
def search_student():
    """
    Search for a student by either Student ID or Name, and display
    the result(s). Prints "No Student Found." if nothing matches.

    Parameters:
        None

    Returns:
        None
    """
    print_header("SEARCH STUDENT")
    print("Search by:\n 1. Student ID\n 2. Student Name")
    choice = input("Enter choice (1/2): ").strip()

    try:
        if choice == "1":
            student_id = get_valid_input("Enter Student ID: ", validation.validate_student_id)
            query = "SELECT * FROM students WHERE student_id = %s"
            row = fetch_data(query, (int(student_id),), fetch_one=True)
            rows = [row] if row else []

        elif choice == "2":
            name = input("Enter Student Name (or part of it): ").strip()
            if not name:
                print(" Search term cannot be empty.")
                return
            query = "SELECT * FROM students WHERE name LIKE %s"
            rows = fetch_data(query, (f"%{name}%",))

        else:
            print(" Invalid choice.")
            return

        if not rows:
            print("\nNo Student Found.")
            return

        for row in rows:
            student = Student(*row[:9])  # ignore created_at column if present
            student.display()

    except Exception as e:
        print(f" Unexpected error while searching: {e}")


# ----------------------------------------------------------------------
# Feature 4: Update Student
# ----------------------------------------------------------------------
def update_student():
    """
    Update a student's phone, email, department, and/or CGPA.
    Only the fields the user provides new values for are changed.

    Parameters:
        None

    Returns:
        None
    """
    print_header("UPDATE STUDENT")
    try:
        student_id = get_valid_input("Enter Student ID to update: ", validation.validate_student_id)
        student_id = int(student_id)

        row = fetch_data("SELECT * FROM students WHERE student_id = %s",
                          (student_id,), fetch_one=True)

        if not row:
            print("\nNo Student Found.")
            return

        student = Student(*row[:9])
        print("\nCurrent details:")
        student.display()

        print("\nLeave a field blank to keep it unchanged.")

        new_phone = input("New Phone (10 digits): ").strip()
        new_email = input("New Email: ").strip()
        new_department = input("New Department: ").strip()
        new_cgpa = input("New CGPA (0-10): ").strip()

        update_fields = []
        update_values = []

        if new_phone:
            is_valid, msg = validation.validate_phone(new_phone)
            if not is_valid:
                print(f" Invalid phone: {msg}. Update cancelled for this field.")
            else:
                update_fields.append("phone = %s")
                update_values.append(new_phone)

        if new_email:
            is_valid, msg = validation.validate_email(new_email)
            if not is_valid:
                print(f" Invalid email: {msg}. Update cancelled for this field.")
            else:
                update_fields.append("email = %s")
                update_values.append(new_email.lower())

        if new_department:
            is_valid, msg = validation.validate_department(new_department)
            if not is_valid:
                print(f" Invalid department: {msg}. Update cancelled for this field.")
            else:
                update_fields.append("department = %s")
                update_values.append(new_department.upper())

        if new_cgpa:
            is_valid, msg = validation.validate_cgpa(new_cgpa)
            if not is_valid:
                print(f" Invalid CGPA: {msg}. Update cancelled for this field.")
            else:
                update_fields.append("cgpa = %s")
                update_values.append(float(new_cgpa))

        if not update_fields:
            print("\nNo valid fields provided. Nothing was updated.")
            return

        update_values.append(student_id)
        query = f"UPDATE students SET {', '.join(update_fields)} WHERE student_id = %s"
        success = execute_query(query, tuple(update_values))

        if success:
            print(f"\n Student ID {student_id} updated successfully!")
        else:
            print("\n Failed to update student. Please try again.")

    except KeyboardInterrupt:
        print("\n Operation cancelled by user.")
    except Exception as e:
        print(f"\n Unexpected error while updating student: {e}")


# ----------------------------------------------------------------------
# Feature 5: Delete Student
# ----------------------------------------------------------------------
def delete_student():
    """
    Delete a student record by Student ID, after asking for
    confirmation.

    Parameters:
        None

    Returns:
        None
    """
    print_header("DELETE STUDENT")
    try:
        student_id = get_valid_input("Enter Student ID to delete: ", validation.validate_student_id)
        student_id = int(student_id)

        row = fetch_data("SELECT * FROM students WHERE student_id = %s",
                          (student_id,), fetch_one=True)

        if not row:
            print("\nNo Student Found.")
            return

        student = Student(*row[:9])
        student.display()

        confirm = input(f"Are you sure you want to delete student "
                         f"'{student.name}' (ID {student_id})? (yes/no): ").strip().lower()

        if confirm != "yes":
            print("\n Deletion cancelled.")
            return

        success = execute_query("DELETE FROM students WHERE student_id = %s", (student_id,))

        if success:
            print(f"\n Student ID {student_id} deleted successfully!")
        else:
            print("\n Failed to delete student. Please try again.")

    except KeyboardInterrupt:
        print("\n Operation cancelled by user.")
    except Exception as e:
        print(f"\n Unexpected error while deleting student: {e}")


# ----------------------------------------------------------------------
# Feature 6: Count Students
# ----------------------------------------------------------------------
def count_students():
    """
    Display the total number of students currently stored.

    Parameters:
        None

    Returns:
        None
    """
    print_header("STUDENT COUNT")
    try:
        result = fetch_data("SELECT COUNT(*) FROM students", fetch_one=True)
        total = result[0] if result else 0
        print(f"Total Students : {total}")
    except Exception as e:
        print(f" Unexpected error while counting students: {e}")


# ----------------------------------------------------------------------
# Feature 7 & 8: Sorting
# ----------------------------------------------------------------------
def sort_students_by_cgpa():
    """
    Display all students sorted by CGPA, highest first.

    Parameters:
        None

    Returns:
        None
    """
    print_header("STUDENTS SORTED BY CGPA (HIGH TO LOW)")
    try:
        query = "SELECT student_id, name, department, cgpa FROM students ORDER BY cgpa DESC"
        rows = fetch_data(query)

        if not rows:
            print(" No students found in the database.")
            return

        print(f"{'ID':<6}{'Name':<20}{'Department':<15}{'CGPA':<6}")
        print("-" * 47)
        for row in rows:
            student_id, name, department, cgpa = row
            print(f"{student_id:<6}{name:<20}{department:<15}{float(cgpa):<6.2f}")

    except Exception as e:
        print(f" Unexpected error while sorting students: {e}")


def sort_students_by_name():
    """
    Display all students sorted by name in ascending (A-Z) order.

    Parameters:
        None

    Returns:
        None
    """
    print_header("STUDENTS SORTED BY NAME (A-Z)")
    try:
        query = "SELECT student_id, name, department, cgpa FROM students ORDER BY name ASC"
        rows = fetch_data(query)

        if not rows:
            print(" No students found in the database.")
            return

        print(f"{'ID':<6}{'Name':<20}{'Department':<15}{'CGPA':<6}")
        print("-" * 47)
        for row in rows:
            student_id, name, department, cgpa = row
            print(f"{student_id:<6}{name:<20}{department:<15}{float(cgpa):<6.2f}")

    except Exception as e:
        print(f" Unexpected error while sorting students: {e}")


# ----------------------------------------------------------------------
# Application startup check
# ----------------------------------------------------------------------
def check_database_connection():
    """
    Verify a database connection can be established before starting
    the main menu loop. Exits gracefully with a helpful message if not.

    Parameters:
        None

    Returns:
        bool: True if connection succeeded, False otherwise.
    """
    connection = connect_database()
    if connection is None:
        print("\n Could not connect to the database.")
        print("   Please check that MySQL is running and that the")
        print("   credentials in config.py are correct, then try again.")
        return False
    connection.close()
    return True


# ----------------------------------------------------------------------
# Main Program Loop
# ----------------------------------------------------------------------
def main():
    """
    Main application loop. Displays the menu, reads the user's choice,
    and dispatches to the relevant feature function until the user
    chooses to exit.

    Parameters:
        None

    Returns:
        None
    """
    if not check_database_connection():
        return

    menu_actions = {
        "1": add_student,
        "2": view_students,
        "3": search_student,
        "4": update_student,
        "5": delete_student,
        "6": count_students,
        "7": sort_students_by_cgpa,
        "8": sort_students_by_name,
    }

    while True:
        try:
            print_menu()
            choice = input("Enter your choice: ").strip()

            if choice == "9":
                print("\nThank you for using the Student Management System. Goodbye!\n")
                break

            action = menu_actions.get(choice)
            if action:
                action()
            else:
                print("\n Invalid choice. Please select an option between 1 and 9.")

        except KeyboardInterrupt:
            print("\n\n Program interrupted by user. Exiting safely...")
            break
        except Exception as e:
            print(f"\n An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()
