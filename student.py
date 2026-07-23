"""
student.py
----------
Defines the Student class — the core data model of the application.

Purpose:
    Demonstrates Object-Oriented Programming (OOP) principles:
    encapsulation of student data and behavior in a single class,
    used throughout the project instead of passing around loose
    variables or dictionaries.
"""


class Student:
    """
    Represents a single student record.

    Attributes:
        student_id (int): Unique identifier (primary key).
        name (str): Full name of the student.
        age (int): Age of the student.
        gender (str): Gender of the student.
        department (str): Academic department (e.g. CSE, ECE).
        year (int): Current academic year (1-5).
        phone (str): 10-digit phone number.
        email (str): Email address.
        cgpa (float): Cumulative Grade Point Average (0-10).
    """

    def __init__(self, student_id, name, age, gender, department,
                 year, phone, email, cgpa):
        """
        Construct a new Student object.

        Parameters:
            student_id (int): Unique student ID.
            name (str): Student's full name.
            age (int): Student's age.
            gender (str): Student's gender.
            department (str): Student's department.
            year (int): Student's academic year.
            phone (str): Student's phone number.
            email (str): Student's email address.
            cgpa (float): Student's CGPA.

        Returns:
            None
        """
        self.student_id = int(student_id)
        self.name = name.strip().title()
        self.age = int(age)
        self.gender = gender.strip().title()
        self.department = department.strip().upper()
        self.year = int(year)
        self.phone = phone.strip()
        self.email = email.strip().lower()
        self.cgpa = float(cgpa)

    def display(self):
        """
        Print a nicely formatted summary of the student's details.

        Parameters:
            None

        Returns:
            None
        """
        print("-" * 45)
        print(f"Student ID   : {self.student_id}")
        print(f"Name         : {self.name}")
        print(f"Age          : {self.age}")
        print(f"Gender       : {self.gender}")
        print(f"Department   : {self.department}")
        print(f"Year         : {self.year}")
        print(f"Phone        : {self.phone}")
        print(f"Email        : {self.email}")
        print(f"CGPA         : {self.cgpa:.2f}")
        print("-" * 45)

    def to_tuple(self):
        """
        Convert the student object into a tuple, ordered to match the
        `students` table's column order. Used for parameterized SQL
        INSERT statements.

        Parameters:
            None

        Returns:
            tuple: (student_id, name, age, gender, department,
                    year, phone, email, cgpa)
        """
        return (
            self.student_id,
            self.name,
            self.age,
            self.gender,
            self.department,
            self.year,
            self.phone,
            self.email,
            self.cgpa,
        )

    def update(self, phone=None, email=None, department=None, cgpa=None):
        """
        Update one or more editable fields on this student object.
        (Phone, email, department, and CGPA are the fields the system
        allows updating, matching the functional requirements.)

        Parameters:
            phone (str, optional): New phone number.
            email (str, optional): New email address.
            department (str, optional): New department.
            cgpa (float, optional): New CGPA.

        Returns:
            None
        """
        if phone is not None:
            self.phone = phone.strip()
        if email is not None:
            self.email = email.strip().lower()
        if department is not None:
            self.department = department.strip().upper()
        if cgpa is not None:
            self.cgpa = float(cgpa)

    def __str__(self):
        """
        Return a compact, one-line string representation of the student.
        Useful for quick debugging/logging.

        Parameters:
            None

        Returns:
            str: A short human-readable summary.
        """
        return (f"[{self.student_id}] {self.name} | {self.department} "
                f"| Year {self.year} | CGPA {self.cgpa:.2f}")
