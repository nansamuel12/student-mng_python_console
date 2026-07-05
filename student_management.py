from dictionary import create_student, get_student_info
from math_utils import generate_id, validate_age
from lists import display_list

def add_student(students):
    """Add a new student to the list."""
    try:
        name = input("Enter student name: ").strip()
        if not name:
            print("Name cannot be empty.")
            return

        age_input = input("Enter age: ").strip()
        age = validate_age(age_input)
        if age is None:
            return

        department = input("Enter department: ").strip()
        if not department:
            print("Department cannot be empty.")
            return

        # Generate ID
        existing_ids = [s["id"] for s in students]
        student_id = generate_id(existing_ids)

        student = create_student(student_id, name, age, department)
        students.append(student)
        print(f"Student {name} added successfully with ID {student_id}!")
    except Exception as e:
        print(f"Error adding student: {e}")

def view_students(students):
    """Display all students."""
    if not students:
        print("No students found.")
        return
    print("\n===== All Students =====")
    display_list([get_student_info(student) for student in students])

def search_student(students):
    """Search for a student by ID or name."""
    if not students:
        print("No students to search.")
        return

    search_term = input("Enter student ID or name to search: ").strip().lower()

    found = False
    for student in students:
        if (str(student["id"]).lower() == search_term or 
            student["name"].lower() == search_term):
            print("\nStudent found:")
            print(get_student_info(student))
            found = True
            break

    if not found:
        print("Student not found.")

def delete_student(students):
    """Delete a student by ID."""
    if not students:
        print("No students to delete.")
        return

    try:
        student_id = int(input("Enter student ID to delete: "))
        for i, student in enumerate(students):
            if student["id"] == student_id:
                deleted = students.pop(i)
                print(f"Student {deleted['name']} deleted successfully.")
                return
        print("Student ID not found.")
    except ValueError:
        print("Invalid ID. Please enter a number.")
    except Exception as e:
        print(f"Error deleting student: {e}")