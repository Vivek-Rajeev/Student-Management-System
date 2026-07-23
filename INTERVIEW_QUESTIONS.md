# Interview Preparation Guide
### Based on the Student Management System Project

This document contains 30+ technical interview questions with detailed
answers, grouped by topic. Use it to prepare for interviews (e.g. Cognizant
GenC Next) where this project may come up.

---

## Python

**1. Why did you separate the project into multiple files (main.py, database.py, student.py, validation.py, config.py) instead of one big script?**
This follows the **Single Responsibility Principle**. Each file has one
clear job: `config.py` holds settings, `database.py` handles persistence,
`student.py` models the data, `validation.py` checks input, and `main.py`
orchestrates the menu. This makes the code easier to test, debug, and
extend — a real interviewer would recognize this as good modular design.

**2. What is the difference between a list and a tuple, and where did you use tuples in this project?**
Lists are mutable and tuples are immutable. I used tuples for query
parameters (e.g. `to_tuple()` in `student.py`) because the values passed
into a SQL query shouldn't change mid-execution, and tuples are slightly
faster and communicate that immutability intent.

**3. What are `*args` used for, and where might they apply here?**
`*args` lets a function accept a variable number of positional arguments.
In `search_student()`, `Student(*row[:9])` unpacks a database row tuple
into the Student constructor's positional parameters.

**4. What is a docstring, and why does every function in this project have one?**
A docstring is a string literal placed as the first statement in a
function/class describing its purpose, parameters, and return value.
They make the code self-documenting, which is critical for maintainability
and is checked by tools like `help()` and IDEs.

**5. Explain Python's exception handling (try/except/finally) as used in this project.**
`try` wraps risky code (like a DB call), `except` catches specific or
general errors so the program doesn't crash, and `finally` (used in
`database.py`) guarantees cleanup code — like closing a connection —
always runs, even if an error occurred.

**6. What's the difference between `is` and `==` in Python?**
`==` compares values for equality; `is` compares object identity (whether
two references point to the same object in memory). We always use `==`
for validating values like ages or emails.

**7. Why use f-strings instead of `.format()` or `%` formatting?**
F-strings (e.g. `f"Total Students : {total}"`) are more readable and
faster at runtime because the expressions are evaluated directly in the
string literal, which is why they're used throughout `main.py`.

---

## MySQL

**8. What is a Primary Key, and why is `student_id` one in this project?**
A Primary Key uniquely identifies each row in a table and cannot be NULL
or duplicated. `student_id` is the Primary Key because every student must
have one unique identifying number, and MySQL enforces that uniqueness
automatically.

**9. What is the difference between `DELETE` and `TRUNCATE`?**
`DELETE` removes rows one at a time (can use a `WHERE` clause, is
rollback-able, and fires triggers), while `TRUNCATE` removes all rows at
once by deallocating data pages (faster, resets auto-increment, but can't
target specific rows).

**10. What is a `DECIMAL(3,2)` column, and why was it used for CGPA?**
`DECIMAL(3,2)` stores a fixed-point number with 3 total digits and 2 after
the decimal point (e.g. 9.10), which avoids the floating-point rounding
errors you'd get with `FLOAT`, and is ideal for values like CGPA that need
exact precision.

**11. What does `TIMESTAMP DEFAULT CURRENT_TIMESTAMP` do?**
It automatically records the exact date and time a row was inserted,
without the application needing to supply that value explicitly.

**12. What is the difference between `WHERE` and `HAVING`?**
`WHERE` filters individual rows before any grouping happens; `HAVING`
filters groups after a `GROUP BY` aggregation. This project only uses
`WHERE` since it doesn't aggregate/group data.

**13. How does `ORDER BY ... DESC` work, and where is it used here?**
`ORDER BY` sorts the result set by a column; `DESC` sorts from highest to
lowest. It's used in `sort_students_by_cgpa()` (`ORDER BY cgpa DESC`) to
show the top-performing students first.

**14. What's the purpose of the `LIKE` operator, and how is it used in the search feature?**
`LIKE` performs pattern matching. `search_student()` uses
`WHERE name LIKE %s` with a parameter of `f"%{name}%"`, meaning "match
any name that contains this substring anywhere," enabling partial-name
search.

---

## CRUD Operations

**15. Walk through how "Add Student" performs a Create operation.**
The user's input is collected and validated field-by-field. Once all
fields pass, `Student.to_tuple()` converts the object into an ordered
tuple, which is passed with a parameterized `INSERT` statement to
`execute_query()` in `database.py`.

**16. How does "View All Students" implement Read?**
It calls `fetch_data()` with a `SELECT` query, which returns a list of
tuples (rows) that are then formatted into an aligned console table.

**17. How does "Update Student" avoid overwriting fields the user didn't intend to change?**
It only adds a field to the dynamic `UPDATE` statement if the user typed
a non-empty new value for it, so leaving a prompt blank preserves the
existing value in the database.

**18. Why does "Delete Student" ask for confirmation before deleting?**
Deletion is irreversible. Asking `"Are you sure? (yes/no)"` is a basic UX
safeguard against destroying data due to a typo or misclick.

---

## OOP (Object-Oriented Programming)

**19. What OOP concepts does the `Student` class demonstrate?**
**Encapsulation** — student attributes and behavior (display, update,
to_tuple) live together in one class instead of loose variables.
Constructors (`__init__`) initialize state, and methods operate on that
state.

**20. What is `self` in Python classes?**
`self` refers to the specific instance of the class the method is being
called on, letting each `Student` object keep its own independent data
(e.g. `self.name`, `self.cgpa`).

**21. Why does `Student.__init__` normalize data (e.g. `.title()`, `.upper()`, `.lower()`)?**
To keep data consistent in the database regardless of how the user typed
it — e.g. "cse", "CSE", and "Cse" all become "CSE" — which makes searching
and comparing values more reliable.

**22. What is method overriding, and does this project use it? (`__str__`)**
Method overriding replaces a behavior inherited from a parent class.
`Student.__str__` overrides Python's default object string
representation so `print(student)` shows a readable summary instead of
a memory address.

---

## Exception Handling

**23. What kinds of errors does this project handle, and how?**
Invalid input (validation.py + retry loops), database connection failures
(`connect_database()` returns `None` and callers check for it), duplicate
Student IDs (`student_id_exists()` check before insert), invalid menu
choices (`menu_actions.get(choice)` with an else branch), and
`KeyboardInterrupt` (Ctrl+C) is caught explicitly so the program exits
cleanly instead of showing a raw traceback.

**24. Why catch `KeyboardInterrupt` specifically instead of a bare `except:`?**
A bare `except:` catches everything, including system-exiting exceptions,
which can hide bugs. Catching `KeyboardInterrupt` specifically lets us
give the user a friendly "operation cancelled" message while still
letting genuinely unexpected errors bubble up or be caught separately by
a broader `Exception` handler.

**25. Why does `execute_query()` call `connection.rollback()` on failure?**
If part of a transaction fails mid-way, `rollback()` undoes any partial
changes so the database is never left in an inconsistent state.

---

## SQL Injection & Security

**26. What is SQL Injection, and how does this project prevent it?**
SQL Injection is when malicious input is crafted to alter the intended SQL
query (e.g. entering `'; DROP TABLE students; --` into a form). This
project always uses **parameterized queries** (`%s` placeholders with a
separate `params` tuple) so user input is never directly concatenated
into SQL strings — the MySQL driver escapes it safely.

**27. Why shouldn't database credentials be hard-coded directly in source files pushed to GitHub?**
Because anyone with repository access (or a public repo) could see and
misuse them. The recommended production approach is to load credentials
from environment variables or a `.env` file excluded via `.gitignore`.

---

## Validation

**28. Why is validation handled in a separate `validation.py` file instead of inline in `main.py`?**
Separation of concerns — validation rules can be reused, unit-tested, and
updated independently of the menu/UI logic.

**29. How is email format validated without an external library?**
Using Python's built-in `re` (regular expressions) module with a pattern
like `^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$` that checks for a
username, `@`, domain, and extension.

**30. Why validate both in the application (Python) and enforce constraints in the database (e.g. `NOT NULL`, `UNIQUE`)?**
Defense in depth — application-level validation gives immediate, friendly
feedback to users, while database constraints are the last line of
defense that protect data integrity even if a bug bypasses the app logic.

---

## Project Design

**31. If you needed to switch this from a console app to a web app, what would change?**
`database.py`, `student.py`, and `validation.py` could be reused almost
unchanged since they don't depend on console I/O. Only `main.py` would be
replaced — e.g. with Flask routes and HTML templates (or FastAPI +
React) calling the same underlying functions.

**32. How would you scale this project to handle thousands of students efficiently?**
Add indexes on frequently searched columns (e.g. `name`), use connection
pooling instead of opening a new connection per query, add pagination to
`view_students()`, and consider caching frequently-read data.

**33. What would you add to make this production-ready?**
User authentication, logging, automated tests (unit + integration),
environment-based configuration, input sanitization at the API layer (if
converted to a web app), and containerization (Docker) for consistent
deployment.
