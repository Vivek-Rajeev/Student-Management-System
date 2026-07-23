-- ============================================================
-- student_management.sql
-- Database schema + sample data for the Student Management System
--
-- HOW TO USE:
--   mysql -u root -p < student_management.sql
--   (or import this file using MySQL Workbench / phpMyAdmin)
-- ============================================================

-- Create the database if it doesn't already exist
CREATE DATABASE IF NOT EXISTS student_management;
USE student_management;

-- Drop the table first if re-running this script during development
DROP TABLE IF EXISTS students;

-- ------------------------------------------------------------
-- Table: students
-- ------------------------------------------------------------
CREATE TABLE students (
    student_id  INT PRIMARY KEY,
    name        VARCHAR(100)   NOT NULL,
    age         INT             NOT NULL,
    gender      VARCHAR(10)    NOT NULL,
    department  VARCHAR(50)    NOT NULL,
    year        INT             NOT NULL,
    phone       VARCHAR(15)    NOT NULL,
    email       VARCHAR(100)   NOT NULL UNIQUE,
    cgpa        DECIMAL(3,2)   NOT NULL,
    created_at  TIMESTAMP      DEFAULT CURRENT_TIMESTAMP
);

-- ------------------------------------------------------------
-- Sample Data: 20 realistic student records
-- ------------------------------------------------------------
INSERT INTO students
    (student_id, name, age, gender, department, year, phone, email, cgpa)
VALUES
    (101, 'Rahul Sharma',   20, 'Male',   'CSE', 3, '9876543210', 'rahul.sharma@example.com', 8.60),
    (102, 'Priya Verma',    21, 'Female', 'DS',  3, '9876543211', 'priya.verma@example.com', 9.10),
    (103, 'Amit Kumar',     19, 'Male',   'ECE', 2, '9876543212', 'amit.kumar@example.com', 7.85),
    (104, 'Sneha Reddy',    20, 'Female', 'CSE', 3, '9876543213', 'sneha.reddy@example.com', 8.95),
    (105, 'Vikram Singh',   22, 'Male',   'MECH',4, '9876543214', 'vikram.singh@example.com', 7.40),
    (106, 'Ananya Iyer',    19, 'Female', 'IT',  2, '9876543215', 'ananya.iyer@example.com', 9.25),
    (107, 'Karthik Raj',    21, 'Male',   'CSE', 3, '9876543216', 'karthik.raj@example.com', 8.10),
    (108, 'Divya Nair',     20, 'Female', 'ECE', 3, '9876543217', 'divya.nair@example.com', 8.75),
    (109, 'Arjun Mehta',    23, 'Male',   'CIVIL',4, '9876543218', 'arjun.mehta@example.com', 6.90),
    (110, 'Pooja Patil',    19, 'Female', 'DS',  2, '9876543219', 'pooja.patil@example.com', 9.40),
    (111, 'Rohan Gupta',    20, 'Male',   'IT',  3, '9876543220', 'rohan.gupta@example.com', 7.60),
    (112, 'Kavya Menon',    21, 'Female', 'CSE', 3, '9876543221', 'kavya.menon@example.com', 8.30),
    (113, 'Siddharth Rao',  22, 'Male',   'MECH',4, '9876543222', 'siddharth.rao@example.com', 7.15),
    (114, 'Neha Joshi',     19, 'Female', 'ECE', 2, '9876543223', 'neha.joshi@example.com', 8.85),
    (115, 'Aditya Pillai',  20, 'Male',   'CSE', 3, '9876543224', 'aditya.pillai@example.com', 9.05),
    (116, 'Meera Krishnan', 21, 'Female', 'IT',  3, '9876543225', 'meera.krishnan@example.com', 8.50),
    (117, 'Suresh Babu',    23, 'Male',   'CIVIL',4, '9876543226', 'suresh.babu@example.com', 6.75),
    (118, 'Ishita Desai',   19, 'Female', 'DS',  2, '9876543227', 'ishita.desai@example.com', 9.30),
    (119, 'Manoj Tiwari',   20, 'Male',   'ECE', 3, '9876543228', 'manoj.tiwari@example.com', 7.95),
    (120, 'Ritika Bansal',  21, 'Female', 'CSE', 3, '9876543229', 'ritika.bansal@example.com', 8.65);

-- ------------------------------------------------------------
-- Quick sanity checks (optional - run manually if you like)
-- ------------------------------------------------------------
-- SELECT * FROM students;
-- SELECT COUNT(*) AS total_students FROM students;
-- SELECT * FROM students ORDER BY cgpa DESC;
