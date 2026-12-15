# Student Management System

A menu-driven Student Management System built using Python and MySQL to manage student records efficiently.

## Features

- Add new student records
- View all student records
- Update existing student details
- Delete student records with confirmation
- Search students by ID
- Input validation for student details
- MySQL database integration

## Technologies Used

- Python
- MySQL
- mysql-connector-python
- python-dotenv

## Project Structure

```text
Student-Management-System/
│
├── main.py
├── database.py
├── student.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/poorvabhosale/Student-Management-System.git
```

2. Open the project folder:

```bash
cd Student-Management-System
```

3. Install the required packages:

```bash
pip install -r requirements.txt
```

4. Create a MySQL database named `student_management` and configure the `students` table.

5. Create a `.env` file using `.env.example` as a reference and enter your local MySQL credentials.

6. Run the application:

```bash
python main.py
```

## Database

The application uses MySQL to store student information, including:

- Student ID
- Name
- Email
- Phone
- Department
- Academic Year

## Author

**Poorva Bhosale**

B.Tech Computer Science and Engineering
