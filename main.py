
from database import connect_database
from student import (
    add_student,
    view_students,
    update_student,
    delete_student,
    search_student
)

def main():
    db = connect_database()

    if db is None:
        return

    while True:
        print("\n================================")
        print("    STUDENT MANAGEMENT SYSTEM")
        print("================================")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Search Student")
        print("6. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_student(db)

        elif choice == "2":
            view_students(db)

        elif choice == "3":
            update_student(db)

        elif choice == "4":
            delete_student(db)

        elif choice == "5":
            search_student(db)

        elif choice == "6":
            print("Thank you for using Student Management System!")
            break

    db.close()
if __name__ == "__main__":
    main()