import mysql.connector
import re

def get_student_details():
    while True:
        name = input("Enter student name: ").strip()

        if name:
            break
        print("Name cannot be empty.")

    while True:
        email = input("Enter email: ").strip()

        if re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
            break
        print("Please enter a valid email.")

    phone = input("Enter phone number: ").strip()
    department = input("Enter department: ").strip()

    while True:
        try:
            year = int(input("Enter academic year (1-4): "))

            if 1 <= year <= 4:
                break

            print("Year must be between 1 and 4.")

        except ValueError:
            print("Please enter a valid number.")

    return name, email, phone, department, year


def add_student(db):
    name, email, phone, department, year = get_student_details()

    cursor = db.cursor()

    query = """
    INSERT INTO students (name, email, phone, department, year)
    VALUES (%s, %s, %s, %s, %s)
    """

    values = (name, email, phone, department, year)

    try:
        cursor.execute(query, values)
        db.commit()
        print("Student added successfully!")

    except mysql.connector.IntegrityError:
        db.rollback()
        print("This email already exists.")

    finally:
        cursor.close()


def view_students(db):
    cursor = db.cursor()

    query = "SELECT * FROM students"

    cursor.execute(query)

    records = cursor.fetchall()

    if records:
        print("\n------ STUDENT RECORDS ------")

        for student in records:
            print("----------------------------")
            print("Student ID:", student[0])
            print("Name:", student[1])
            print("Email:", student[2])
            print("Phone:", student[3])
            print("Department:", student[4])
            print("Year:", student[5])

    else:
        print("No student records found.")

    cursor.close()

def update_student(db):
    student_id = int(input("Enter Student ID to update: "))

    cursor = db.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE student_id = %s",
        (student_id,)
    )

    student = cursor.fetchone()

    if student:
        print("\nEnter updated details:")

        name = input("Enter new name: ")
        email = input("Enter new email: ")
        phone = input("Enter new phone: ")
        department = input("Enter new department: ")
        year = int(input("Enter new academic year: "))

        query = """
        UPDATE students
        SET name = %s, email = %s, phone = %s,
            department = %s, year = %s
        WHERE student_id = %s
        """

        values = (name, email, phone, department, year, student_id)

        cursor.execute(query, values)
        db.commit()

        print("Student updated successfully!")

    else:
        print("Student ID not found.")

    cursor.close()


def delete_student(db):
    try:
        student_id = int(input("Enter Student ID to delete: "))

    except ValueError:
        print("Please enter a valid Student ID.")
        return

    cursor = db.cursor()

    cursor.execute(
        "SELECT name FROM students WHERE student_id = %s",
        (student_id,)
    )

    student = cursor.fetchone()

    if student:
        print("\nStudent Name:", student[0])

        confirm = input("Are you sure you want to delete? (yes/no): ")

        if confirm.lower() == "yes":
            cursor.execute(
                "DELETE FROM students WHERE student_id = %s",
                (student_id,)
            )

            db.commit()
            print("Student deleted successfully!")

        else:
            print("Deletion cancelled.")

    else:
        print("Student ID not found.")

    cursor.close()

def search_student(db):
    student_id = input("Enter Student ID to search: ")

    cursor = db.cursor()

    query = "SELECT * FROM students WHERE student_id = %s"

    cursor.execute(query, (student_id,))

    student = cursor.fetchone()

    if student:
        print("\n------ STUDENT DETAILS ------")
        print("Student ID:", student[0])
        print("Name:", student[1])
        print("Email:", student[2])
        print("Phone:", student[3])
        print("Department:", student[4])
        print("Year:", student[5])
    else:
        print("Student not found.")

    cursor.close()