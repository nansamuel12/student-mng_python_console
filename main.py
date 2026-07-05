from student_management import add_student, view_students, search_student, delete_student
from file_handling import save_to_file, load_from_file

def main():
    students = load_from_file()  # Load on startup
    print("===== Student Management System =====")
    
    while True:
        print("\nMenu:")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Delete Student")
        print("5. Save Students")
        print("6. Load Students")
        print("7. Exit")
        
        choice = input("\nEnter your choice (1-7): ").strip()
        
        if choice == "1":
            add_student(students)
        elif choice == "2":
            view_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            delete_student(students)
        elif choice == "5":
            save_to_file(students)
        elif choice == "6":
            students = load_from_file()
            print("Students reloaded from file.")
        elif choice == "7":
            print("Thank you for using Student Management System! 👋")
            save_to_file(students)  # Auto-save on exit
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()