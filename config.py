"""
config.py
----------
Central configuration file for the Student Management System.

Purpose:
    Stores database connection credentials in one place so that
    other modules (database.py) can import them instead of hard-coding
    sensitive values throughout the project.

IMPORTANT:
    Update the values below to match your local MySQL installation
    before running the application. In a real production project,
    these values should be loaded from environment variables (.env)
    instead of being hard-coded — see the README for guidance.
"""

# ------------------------------------------------------------------
# MySQL Database Configuration
# ------------------------------------------------------------------
DB_CONFIG = {
    "host": "localhost",       # MySQL server address (usually localhost)
    "user": "root",            # Your MySQL username
    "password": "Vampire2",  # Your MySQL password  <-- CHANGE THIS
    "database": "student_management",  # Database created via student_management.sql
    "port": 3306,               # Default MySQL port
}
