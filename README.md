# 🔎 Crime Records Management System (CRMS)

> A full-stack web application for managing crime records, criminal profiles, victim data, and police officer assignments — built as a Final Year College Project.

---

## 📋 Table of Contents

- [Description](#description)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Database Schema](#database-schema)
- [Setup Instructions](#setup-instructions)
- [How to Run](#how-to-run)
- [Screenshots](#screenshots)
- [Sample SQL Queries](#sample-sql-queries)

---

## 📝 Description

The Crime Records Management System (CRMS) is a web-based application that allows police departments or administrative bodies to manage crime data digitally. It replaces manual paperwork with a clean, structured database-driven interface. Officers can register crimes, link criminals and victims to incidents, and track the investigation status of each case.

---

## ✅ Features

- 📁 **Crime Management** — Register crime incidents with type, date, location, and status
- 👤 **Criminal Records** — Add criminals and link them to crimes
- 🩺 **Victim Records** — Record victim details associated with crimes
- 🛡️ **Officer Management** — Maintain a roster of police officers with badge numbers
- 🔗 **Investigations** — Assign investigating officers to crime cases
- 🔍 **Live Search** — Filter any table by keyword in real-time
- 📊 **Dashboard** — Summary statistics for all records
- 🎨 **Dark UI** — Professional law-enforcement themed interface

---

## 🛠️ Tech Stack

| Layer      | Technology              |
|------------|-------------------------|
| Frontend   | HTML5, CSS3, JavaScript |
| Backend    | Python 3.x, Flask       |
| Database   | MySQL                   |
| Connector  | mysql-connector-python  |
| Fonts      | Google Fonts (Rajdhani, Barlow) |

---

## 📁 Project Structure

```
crms/
│
├── app.py                  # Flask backend (routes, DB logic)
├── database.sql            # MySQL schema + sample data
├── README.md               # This file
│
├── templates/              # Jinja2 HTML templates
│   ├── base.html           # Shared layout (navbar, footer)
│   ├── index.html          # Dashboard / Home page
│   ├── add_crime.html      # Add Crime form
│   ├── add_criminal.html   # Add Criminal form
│   ├── add_victim.html     # Add Victim form
│   ├── add_officer.html    # Add Officer form
│   ├── view_crimes.html    # Crime records table
│   ├── view_criminals.html # Criminal records table
│   ├── view_victims.html   # Victim records table
│   └── view_officers.html  # Officer roster table
│
└── static/
    └── style.css           # Main stylesheet
```

---

## 🗄️ Database Schema

```
crime_db
├── Crime          (crime_id, type, date, location, status)
├── Criminal       (criminal_id, name, age, gender, crime_id → Crime)
├── Victim         (victim_id, name, age, crime_id → Crime)
├── Police_Officer (officer_id, name, rank, badge_no)
└── Investigation  (investigation_id, crime_id → Crime, officer_id → Police_Officer, assigned_date)
```

---

## ⚙️ Setup Instructions

### Prerequisites

Make sure the following are installed on your system:

- Python 3.8 or higher → https://www.python.org/downloads/
- MySQL Server 8.0+ → https://dev.mysql.com/downloads/
- pip (comes with Python)

---

### Step 1 — Clone / Download the Project

```bash
# If using git:
git clone https://github.com/your-username/crms.git
cd crms

# Or simply extract the ZIP file and open the folder.
```

---

### Step 2 — Set Up the MySQL Database

1. Open **MySQL Workbench** or the **MySQL command line**
2. Run the SQL script:

```sql
-- In MySQL CLI:
mysql -u root -p < database.sql

-- OR paste the contents of database.sql into MySQL Workbench and Execute
```

This will:
- Create the `crime_db` database
- Create all 5 tables with constraints
- Insert sample data (8 crimes, 10 criminals, 8 victims, 5 officers)

---

### Step 3 — Install Python Dependencies

```bash
pip install flask mysql-connector-python
```

---

### Step 4 — Configure Database Credentials in app.py

Open `app.py` and update the `DB_CONFIG` section:

```python
DB_CONFIG = {
    "host":     "localhost",
    "user":     "root",       # ← your MySQL username
    "password": "yourpassword", # ← your MySQL password
    "database": "crime_db"
}
```

---

## ▶️ How to Run

```bash
# From the project folder:
python app.py
```

Open your browser and go to:

```
http://127.0.0.1:5000
```

You should see the CRMS Dashboard with statistics loaded from the database.

---

## 🖼️ Screenshots

> *(Replace placeholders below with actual screenshots after running the project)*

| Page | Description |
|------|-------------|
| `screenshot_dashboard.png` | Dashboard with statistics and quick-action cards |
| `screenshot_crimes.png`    | Crime records table with live search |
| `screenshot_criminals.png` | Criminal records with linked crime data |
| `screenshot_add_crime.png` | Add Crime form with officer assignment |

---

## 🔍 Sample SQL Queries

```sql
-- 1. All crimes with assigned officer
SELECT c.crime_id, c.type, c.status, po.name AS officer
FROM Crime c
LEFT JOIN Investigation i ON c.crime_id = i.crime_id
LEFT JOIN Police_Officer po ON i.officer_id = po.officer_id;

-- 2. Criminals with linked crime details
SELECT cr.name AS criminal, c.type AS crime, c.date, c.status
FROM Criminal cr
JOIN Crime c ON cr.crime_id = c.crime_id;

-- 3. Full case summary
SELECT c.type, c.date, v.name AS victim, cr.name AS criminal, po.name AS officer
FROM Crime c
LEFT JOIN Victim v ON c.crime_id = v.crime_id
LEFT JOIN Criminal cr ON c.crime_id = cr.crime_id
LEFT JOIN Investigation i ON c.crime_id = i.crime_id
LEFT JOIN Police_Officer po ON i.officer_id = po.officer_id;
```

---

## 👨‍💻 Author

- **Project**: Crime Records Management System
- **Course**: B.E. / B.Tech — Final Year Project
- **Year**: 2024–2025

---

## 📄 License

This project is developed for educational purposes as a final year college project.
