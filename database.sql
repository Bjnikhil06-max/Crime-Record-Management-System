-- ============================================================
-- Crime Records Management System (CRMS) - Database Script
-- Database: MySQL
-- ============================================================

-- Create and select database
CREATE DATABASE IF NOT EXISTS crime_db;
USE crime_db;

-- ============================================================
-- TABLE CREATION
-- ============================================================

-- Drop tables in reverse dependency order (if re-running)
DROP TABLE IF EXISTS Investigation;
DROP TABLE IF EXISTS Criminal;
DROP TABLE IF EXISTS Victim;
DROP TABLE IF EXISTS Crime;
DROP TABLE IF EXISTS Police_Officer;

-- 1. Crime Table
CREATE TABLE Crime (
    crime_id    INT AUTO_INCREMENT PRIMARY KEY,
    type        VARCHAR(100) NOT NULL,
    date        DATE NOT NULL,
    location    VARCHAR(255) NOT NULL,
    status      ENUM('Open', 'Under Investigation', 'Closed') NOT NULL DEFAULT 'Open'
);

-- 2. Criminal Table
CREATE TABLE Criminal (
    criminal_id INT AUTO_INCREMENT PRIMARY KEY,
    name        VARCHAR(150) NOT NULL,
    age         INT NOT NULL CHECK (age > 0 AND age < 120),
    gender      ENUM('Male', 'Female', 'Other') NOT NULL,
    crime_id    INT NOT NULL,
    CONSTRAINT fk_criminal_crime FOREIGN KEY (crime_id) REFERENCES Crime(crime_id) ON DELETE CASCADE
);

-- 3. Victim Table
CREATE TABLE Victim (
    victim_id   INT AUTO_INCREMENT PRIMARY KEY,
    name        VARCHAR(150) NOT NULL,
    age         INT NOT NULL CHECK (age > 0 AND age < 120),
    crime_id    INT NOT NULL,
    CONSTRAINT fk_victim_crime FOREIGN KEY (crime_id) REFERENCES Crime(crime_id) ON DELETE CASCADE
);

-- 4. Police Officer Table
CREATE TABLE Police_Officer (
    officer_id  INT AUTO_INCREMENT PRIMARY KEY,
    name        VARCHAR(150) NOT NULL,
    rank        VARCHAR(100) NOT NULL,
    badge_no    VARCHAR(50) UNIQUE NOT NULL
);

-- 5. Investigation Table (Junction: Crime ↔ Officer)
CREATE TABLE Investigation (
    investigation_id INT AUTO_INCREMENT PRIMARY KEY,
    crime_id         INT NOT NULL,
    officer_id       INT NOT NULL,
    assigned_date    DATE NOT NULL DEFAULT (CURRENT_DATE),
    CONSTRAINT fk_inv_crime   FOREIGN KEY (crime_id)   REFERENCES Crime(crime_id)          ON DELETE CASCADE,
    CONSTRAINT fk_inv_officer FOREIGN KEY (officer_id) REFERENCES Police_Officer(officer_id) ON DELETE CASCADE,
    UNIQUE KEY uq_crime_officer (crime_id, officer_id)
);

-- ============================================================
-- SAMPLE DATA (INSERT)
-- ============================================================

-- Police Officers
INSERT INTO Police_Officer (name, rank, badge_no) VALUES
('Rajan Subramaniam',  'Inspector',        'TN-1001'),
('Priya Chandrasekhar','Sub-Inspector',    'TN-1002'),
('Arvind Murugesan',   'Deputy Inspector', 'TN-1003'),
('Kavitha Nair',       'Inspector',        'TN-1004'),
('Sathish Kumar',      'Constable',        'TN-1005');

-- Crimes
INSERT INTO Crime (type, date, location, status) VALUES
('Theft',          '2024-01-15', 'Anna Nagar, Chennai',        'Closed'),
('Robbery',        '2024-02-20', 'T. Nagar, Chennai',          'Under Investigation'),
('Assault',        '2024-03-05', 'Velachery, Chennai',         'Open'),
('Cybercrime',     '2024-04-10', 'Tambaram, Chennai',          'Under Investigation'),
('Vandalism',      '2024-05-18', 'Mylapore, Chennai',          'Closed'),
('Fraud',          '2024-06-22', 'Adyar, Chennai',             'Open'),
('Kidnapping',     '2024-07-30', 'Kodambakkam, Chennai',       'Under Investigation'),
('Drug Possession','2024-08-14', 'Perambur, Chennai',          'Closed');

-- Criminals
INSERT INTO Criminal (name, age, gender, crime_id) VALUES
('Murugan Selvam',   34, 'Male',   1),
('Arun Babu',        27, 'Male',   2),
('Deepa Rajan',      31, 'Female', 3),
('Karthik Ponnusamy',22, 'Male',   4),
('Suresh Natarajan', 45, 'Male',   5),
('Leela Krishnan',   38, 'Female', 6),
('Bala Subramani',   29, 'Male',   7),
('Vinod Sekar',      33, 'Male',   8),
('Ramesh Pillai',    41, 'Male',   2),
('Sunita Sharma',    26, 'Female', 4);

-- Victims
INSERT INTO Victim (name, age, crime_id) VALUES
('Anita Raghunath',  52, 1),
('Balaji Venkatesh', 44, 2),
('Chitra Mohan',     37, 3),
('Dinesh Iyer',      60, 4),
('Eswari Palani',    28, 5),
('Fathima Begum',    33, 6),
('Ganesh Rao',       55, 7),
('Hema Priya',       24, 8);

-- Investigations
INSERT INTO Investigation (crime_id, officer_id, assigned_date) VALUES
(1, 1, '2024-01-16'),
(2, 2, '2024-02-21'),
(3, 3, '2024-03-06'),
(4, 1, '2024-04-11'),
(5, 4, '2024-05-19'),
(6, 2, '2024-06-23'),
(7, 5, '2024-07-31'),
(8, 3, '2024-08-15');

-- ============================================================
-- SAMPLE SELECT QUERIES WITH JOINs
-- ============================================================

-- Query 1: List all crimes with their assigned investigating officer
SELECT
    c.crime_id,
    c.type          AS crime_type,
    c.date          AS crime_date,
    c.location,
    c.status,
    po.name         AS officer_name,
    po.rank         AS officer_rank
FROM Crime c
LEFT JOIN Investigation i  ON c.crime_id   = i.crime_id
LEFT JOIN Police_Officer po ON i.officer_id = po.officer_id
ORDER BY c.date DESC;

-- Query 2: List criminals with the crime they are linked to
SELECT
    cr.criminal_id,
    cr.name     AS criminal_name,
    cr.age,
    cr.gender,
    c.type      AS crime_type,
    c.date      AS crime_date,
    c.location,
    c.status
FROM Criminal cr
JOIN Crime c ON cr.crime_id = c.crime_id
ORDER BY c.date DESC;

-- Query 3: Full case summary — crime, victim, criminal, and officer
SELECT
    c.crime_id,
    c.type          AS crime_type,
    c.date,
    c.location,
    c.status,
    v.name          AS victim_name,
    cr.name         AS criminal_name,
    po.name         AS officer_name,
    po.rank
FROM Crime c
LEFT JOIN Victim         v  ON c.crime_id   = v.crime_id
LEFT JOIN Criminal       cr ON c.crime_id   = cr.crime_id
LEFT JOIN Investigation  i  ON c.crime_id   = i.crime_id
LEFT JOIN Police_Officer po ON i.officer_id = po.officer_id
ORDER BY c.date DESC;
