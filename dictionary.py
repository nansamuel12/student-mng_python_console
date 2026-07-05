def create_student(student_id, name, age, department):
    """Create a student dictionary."""
    return {
        "id": student_id,
        "name": name,
        "age": age,
        "department": department
    }

def get_student_info(student):
    """Return formatted student info."""
    return f"ID: {student['id']}, Name: {student['name']}, Age: {student['age']}, Department: {student['department']}"

def update_student(student, key, value):
    """Update a field in student dictionary (bonus function)."""
    if key in student:
        student[key] = value
        return True
    return False