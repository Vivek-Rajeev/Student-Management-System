"""
validation.py
--------------
Contains all input-validation logic for the Student Management System.

Purpose:
    Keeping validation separate from business logic (student.py) and
    database logic (database.py) follows the Single Responsibility
    Principle — each file has ONE clear job.

Every function in this file returns a tuple: (is_valid: bool, message: str)
so the calling code can decide what to do (retry, show error, etc.).
"""

import re


def validate_name(name):
    """
    Validate a student's name.

    Rules:
        - Cannot be empty.
        - Cannot contain digits.
        - Must contain only letters, spaces, and common name characters
          (apostrophes, hyphens).

    Parameters:
        name (str): The name entered by the user.

    Returns:
        tuple: (bool, str) -> (True, "Valid") if valid,
               (False, "<error message>") if invalid.
    """
    if not name or not name.strip():
        return False, "Name cannot be empty."

    if any(char.isdigit() for char in name):
        return False, "Name cannot contain numbers."

    # Allow letters, spaces, apostrophes and hyphens only
    if not re.match(r"^[A-Za-z\s'-]+$", name):
        return False, "Name can only contain letters, spaces, hyphens and apostrophes."

    return True, "Valid"


def validate_age(age):
    """
    Validate a student's age.

    Rules:
        - Must be an integer.
        - Must be between 17 and 30 (inclusive).

    Parameters:
        age (str | int): The age entered by the user.

    Returns:
        tuple: (bool, str)
    """
    try:
        age = int(age)
    except (ValueError, TypeError):
        return False, "Age must be a valid whole number."

    if age < 17 or age > 30:
        return False, "Age must be between 17 and 30."

    return True, "Valid"


def validate_phone(phone):
    """
    Validate a student's phone number.

    Rules:
        - Must be exactly 10 digits.
        - Must contain digits only (no spaces, dashes, or symbols).

    Parameters:
        phone (str): The phone number entered by the user.

    Returns:
        tuple: (bool, str)
    """
    if not phone or not phone.isdigit():
        return False, "Phone number must contain digits only."

    if len(phone) != 10:
        return False, "Phone number must be exactly 10 digits."

    return True, "Valid"


def validate_email(email):
    """
    Validate a student's email address using a standard regex pattern.

    Rules:
        - Must follow the standard "name@domain.extension" format.

    Parameters:
        email (str): The email entered by the user.

    Returns:
        tuple: (bool, str)
    """
    pattern = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"

    if not email or not re.match(pattern, email):
        return False, "Please enter a valid email address (e.g. name@example.com)."

    return True, "Valid"


def validate_cgpa(cgpa):
    """
    Validate a student's CGPA.

    Rules:
        - Must be a number (int or float).
        - Must be between 0 and 10 (inclusive).

    Parameters:
        cgpa (str | float): The CGPA entered by the user.

    Returns:
        tuple: (bool, str)
    """
    try:
        cgpa = float(cgpa)
    except (ValueError, TypeError):
        return False, "CGPA must be a valid number."

    if cgpa < 0 or cgpa > 10:
        return False, "CGPA must be between 0 and 10."

    return True, "Valid"


def validate_gender(gender):
    """
    Validate the gender field.

    Rules:
        - Cannot be empty.
        - Must be one of: Male, Female, Other (case-insensitive).

    Parameters:
        gender (str): The gender entered by the user.

    Returns:
        tuple: (bool, str)
    """
    valid_options = {"male", "female", "other"}

    if not gender or gender.strip().lower() not in valid_options:
        return False, "Gender must be Male, Female, or Other."

    return True, "Valid"


def validate_department(department):
    """
    Validate the department field.

    Rules:
        - Cannot be empty.
        - Must not contain only whitespace.
        - Reasonable max length (matches DB column VARCHAR(50)).

    Parameters:
        department (str): The department entered by the user.

    Returns:
        tuple: (bool, str)
    """
    if not department or not department.strip():
        return False, "Department cannot be empty."

    if len(department) > 50:
        return False, "Department name is too long (max 50 characters)."

    return True, "Valid"


def validate_year(year):
    """
    Validate the academic year field.

    Rules:
        - Must be an integer between 1 and 5 (covers UG/PG durations).

    Parameters:
        year (str | int): The year entered by the user.

    Returns:
        tuple: (bool, str)
    """
    try:
        year = int(year)
    except (ValueError, TypeError):
        return False, "Year must be a valid whole number."

    if year < 1 or year > 5:
        return False, "Year must be between 1 and 5."

    return True, "Valid"


def validate_student_id(student_id):
    """
    Validate a student ID.

    Rules:
        - Must be a positive integer.

    Parameters:
        student_id (str | int): The student ID entered by the user.

    Returns:
        tuple: (bool, str)
    """
    try:
        student_id = int(student_id)
    except (ValueError, TypeError):
        return False, "Student ID must be a valid whole number."

    if student_id <= 0:
        return False, "Student ID must be a positive number."

    return True, "Valid"
