# 🎓 Student Management System

A complete, beginner-friendly **console-based Student Management System**
built with **Python** and **MySQL**, demonstrating CRUD operations,
Object-Oriented Programming, input validation, and secure database
connectivity. Designed to be clean, modular, and interview-ready for
software engineering roles.

---

## 📋 Project Overview

This project lets you manage student records (add, view, search, update,
delete, count, and sort) through a console menu, backed by a MySQL
database. It's built to showcase solid software engineering fundamentals:
modular file structure, parameterized SQL queries, OOP design, and proper
exception handling — all commented for beginners to follow.

---

## ✨ Features

| # | Feature | Description |
|---|---------|-------------|
| 1 | Add Student | Validates and inserts a new student record |
| 2 | View All Students | Displays all students in a formatted table |
| 3 | Search Student | Search by Student ID or Name |
| 4 | Update Student | Edit phone, email, department, and/or CGPA |
| 5 | Delete Student | Remove a record by ID, with confirmation prompt |
| 6 | Count Students | Shows total number of students |
| 7 | Sort by CGPA | Highest CGPA shown first |
| 8 | Sort by Name | Alphabetical (A-Z) order |
| 9 | Exit | Safely closes the program |

---

## 🛠 Technology Stack

- **Python 3.x**
- **MySQL**
- **mysql-connector-python**
- **VS Code**
- **Git & GitHub**

---

## 📁 Folder Structure

```
Student_Management_System/
├── main.py                  # Entry point — console menu & feature logic
├── database.py               # Reusable DB connection/query functions
├── student.py                 # Student OOP class
├── validation.py               # Input validation rules
├── config.py                    # Database credentials/config
├── requirements.txt              # Python dependencies
├── README.md                      # This file
├── INTERVIEW_QUESTIONS.md          # 30+ interview Q&A
├── RESUME_BULLETS.md                # ATS-friendly resume bullets
├── student_management.sql            # DB schema + sample data
├── LICENSE                            # MIT License
├── screenshots/                        # App screenshots
│   ├── home.png
│   ├── add_student.png
│   ├── update_student.png
│   ├── delete_student.png
│   └── search_student.png
└── .gitignore
```

---

## ⚙️ Installation Steps

1. **Clone the repository**
   ```bash
   git clone https://github.com/<your-username>/Student_Management_System.git
   cd Student_Management_System
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   # Windows:
   venv\Scripts\activate
   # macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

---

## 🗄 Database Setup

1. Make sure MySQL Server is installed and running.
2. Import the schema and sample data:
   ```bash
   mysql -u root -p < student_management.sql
   ```
   This creates the `student_management` database, the `students` table,
   and inserts 20 sample records automatically.

3. Open `config.py` and update the credentials to match your MySQL setup:
   ```python
   DB_CONFIG = {
       "host": "localhost",
       "user": "root",
       "password": "your_password",   # <-- update this
       "database": "student_management",
       "port": 3306,
   }
   ```

---

## ▶️ How to Run

```bash
python main.py
```

You'll see the main menu:

```
============================================================
              STUDENT MANAGEMENT SYSTEM
============================================================

 1. Add Student
 2. View All Students
 3. Search Student
 4. Update Student
 5. Delete Student
 6. Count Students
 7. Sort Students by CGPA
 8. Sort Students by Name
 9. Exit

============================================================
Enter your choice:
```

---

## 📸 Screenshots

> Add your own screenshots to the `screenshots/` folder (see
> `screenshots/README.md` for instructions), then reference them below:

| Home Menu | Add Student | Search Student |
|-----------|-------------|----------------|
| ![Home](screenshots/home.png) | ![Add](screenshots/add_student.png) | ![Search](screenshots/search_student.png) |

---

## 🚀 Future Enhancements

- User Authentication & Role-Based Access (Admin/Student)
- Export records to Excel / PDF
- Advanced search filters (by department, year, CGPA range)
- GUI version using Tkinter
- Full Flask/Django web version
- REST API for third-party integration
- Docker containerization
- Cloud deployment (AWS/Azure/Render)

---

## 🎯 Interview Questions

See [`INTERVIEW_QUESTIONS.md`](INTERVIEW_QUESTIONS.md) for 30+ technical
interview questions and answers covering Python, MySQL, CRUD, OOP,
exception handling, SQL injection prevention, and project design —
directly based on this codebase.

---

## 💼 Resume Description

See [`RESUME_BULLETS.md`](RESUME_BULLETS.md) for 4 ATS-friendly bullet
points you can add directly to your resume's Projects section.

---

## 📚 Learning Outcomes

By building this project, you will practice:

- Structuring a multi-file Python application (separation of concerns)
- Connecting Python to MySQL with `mysql-connector-python`
- Writing parameterized SQL queries to prevent SQL injection
- Applying Object-Oriented Programming (classes, constructors, methods)
- Validating user input with regular expressions
- Handling exceptions gracefully (DB errors, invalid input, interrupts)
- Designing a clean, professional console UI
- Preparing a project for a resume and technical interviews

---

## 📄 License

This project is licensed under the [MIT License](LICENSE) — free to use,
modify, and distribute.

---

## 🏷 Suggested Repository Tags

`python` `mysql` `crud` `oop` `student-management-system` `console-app`
`beginner-project` `dbms` `sql` `portfolio-project`

---

## 📝 Suggested Commit Messages

```
Initial commit: project structure and README
Add database schema and sample student data
Implement database connection and query helper functions
Add Student class with OOP design
Implement input validation module
Add Add/View/Search student features
Add Update and Delete student features
Add Count and Sort features
Add exception handling across all modules
Add interview questions and resume bullet points
Final polish: docstrings, formatting, and README
```
