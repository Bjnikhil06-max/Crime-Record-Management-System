"""
Crime Records Management System (CRMS)
Flask Backend — app.py
"""

from flask import Flask, render_template, request, redirect, url_for, flash
import mysql.connector
from mysql.connector import Error
from datetime import date

app = Flask(__name__)
app.secret_key = "crms_secret_key_2024"  # Required for flash messages

# ─────────────────────────────────────────────
# Database Configuration
# Update HOST, USER, PASSWORD to match your MySQL setup
# ─────────────────────────────────────────────
DB_CONFIG = {
    "host":     "localhost",
    "user":     "root",       # change if needed
    "password": "BJN@@2006",           # change to your MySQL password
    "database": "crime_db"
}


def get_db_connection():
    """Return a new MySQL connection, or None on failure."""
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        return conn
    except Error as e:
        print(f"[DB ERROR] {e}")
        return None


# ─────────────────────────────────────────────
# Home Page
# ─────────────────────────────────────────────
@app.route("/")
def index():
    conn = get_db_connection()
    stats = {"crimes": 0, "criminals": 0, "victims": 0, "officers": 0}
    if conn:
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM Crime")
        stats["crimes"] = cursor.fetchone()[0]
        cursor.execute("SELECT COUNT(*) FROM Criminal")
        stats["criminals"] = cursor.fetchone()[0]
        cursor.execute("SELECT COUNT(*) FROM Victim")
        stats["victims"] = cursor.fetchone()[0]
        cursor.execute("SELECT COUNT(*) FROM police_officer")
        stats["officers"] = cursor.fetchone()[0]
        cursor.close()
        conn.close()
    return render_template("index.html", stats=stats)


# ─────────────────────────────────────────────
# View All Crimes
# ─────────────────────────────────────────────
@app.route("/crimes")
def view_crimes():
    conn = get_db_connection()
    crimes = []
    if conn:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT
                c.crime_id,
                c.type,
                c.date,
                c.location,
                c.status,
                po.name  AS officer_name,
                po.officer_rank AS officer_rank
            FROM Crime c
            LEFT JOIN Investigation  i  ON c.crime_id   = i.crime_id
            LEFT JOIN police_officer po ON i.officer_id = po.officer_id
            ORDER BY c.date DESC
        """)
        crimes = cursor.fetchall()
        cursor.close()
        conn.close()
    return render_template("view_crimes.html", crimes=crimes)


# ─────────────────────────────────────────────
# Add Crime — GET shows form, POST saves to DB
# ─────────────────────────────────────────────
@app.route("/add_crime", methods=["GET", "POST"])
def add_crime():
    conn = get_db_connection()
    officers = []
    if conn:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT officer_id, name, officer_rank FROM police_officer ORDER BY name")
        officers = cursor.fetchall()
        cursor.close()

    if request.method == "POST":
        crime_type = request.form.get("type", "").strip()
        crime_date = request.form.get("date", "").strip()
        location   = request.form.get("location", "").strip()
        status     = request.form.get("status", "Open").strip()
        officer_id = request.form.get("officer_id", "").strip()

        # Basic validation
        if not all([crime_type, crime_date, location]):
            flash("Please fill in all required fields.", "error")
            return render_template("add_crime.html", officers=officers)

        if conn:
            try:
                cursor = conn.cursor()
                # Insert crime
                cursor.execute(
                    "INSERT INTO Crime (type, date, location, status) VALUES (%s, %s, %s, %s)",
                    (crime_type, crime_date, location, status)
                )
                new_crime_id = cursor.lastrowid

                # Assign officer if selected
                if officer_id:
                    cursor.execute(
                        "INSERT INTO Investigation (crime_id, officer_id) VALUES (%s, %s)",
                        (new_crime_id, int(officer_id))
                    )
                conn.commit()
                flash("Crime record added successfully!", "success")
                return redirect(url_for("view_crimes"))
            except Error as e:
                conn.rollback()
                flash(f"Database error: {e}", "error")
            finally:
                cursor.close()
                conn.close()

    if conn:
        conn.close()
    return render_template("add_crime.html", officers=officers)


# ─────────────────────────────────────────────
# View All Criminals
# ─────────────────────────────────────────────
@app.route("/criminals")
def view_criminals():
    conn = get_db_connection()
    criminals = []
    if conn:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT
                cr.criminal_id,
                cr.name,
                cr.age,
                cr.gender,
                c.crime_id,
                c.type     AS crime_type,
                c.date     AS crime_date,
                c.location,
                c.status
            FROM Criminal cr
            JOIN Crime c ON cr.crime_id = c.crime_id
            ORDER BY cr.criminal_id DESC
        """)
        criminals = cursor.fetchall()
        cursor.close()
        conn.close()
    return render_template("view_criminals.html", criminals=criminals)


# ─────────────────────────────────────────────
# Add Criminal — GET shows form, POST saves to DB
# ─────────────────────────────────────────────
@app.route("/add_criminal", methods=["GET", "POST"])
def add_criminal():
    conn = get_db_connection()
    crimes = []
    if conn:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT crime_id, type, date, location FROM Crime ORDER BY date DESC")
        crimes = cursor.fetchall()
        cursor.close()

    if request.method == "POST":
        name     = request.form.get("name", "").strip()
        age      = request.form.get("age", "").strip()
        gender   = request.form.get("gender", "").strip()
        crime_id = request.form.get("crime_id", "").strip()

        if not all([name, age, gender, crime_id]):
            flash("Please fill in all required fields.", "error")
            return render_template("add_criminal.html", crimes=crimes)

        if conn:
            try:
                cursor = conn.cursor()
                cursor.execute(
                    "INSERT INTO Criminal (name, age, gender, crime_id) VALUES (%s, %s, %s, %s)",
                    (name, int(age), gender, int(crime_id))
                )
                conn.commit()
                flash("Criminal record added successfully!", "success")
                return redirect(url_for("view_criminals"))
            except Error as e:
                conn.rollback()
                flash(f"Database error: {e}", "error")
            finally:
                cursor.close()
                conn.close()

    if conn:
        conn.close()
    return render_template("add_criminal.html", crimes=crimes)


# ─────────────────────────────────────────────
# View Victims
# ─────────────────────────────────────────────
@app.route("/victims")
def view_victims():
    conn = get_db_connection()
    victims = []
    if conn:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT
                v.victim_id,
                v.name,
                v.age,
                c.crime_id,
                c.type     AS crime_type,
                c.date     AS crime_date,
                c.location,
                c.status
            FROM Victim v
            JOIN Crime c ON v.crime_id = c.crime_id
            ORDER BY v.victim_id DESC
        """)
        victims = cursor.fetchall()
        cursor.close()
        conn.close()
    return render_template("view_victims.html", victims=victims)


# ─────────────────────────────────────────────
# Add Victim
# ─────────────────────────────────────────────
@app.route("/add_victim", methods=["GET", "POST"])
def add_victim():
    conn = get_db_connection()
    crimes = []
    if conn:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT crime_id, type, date, location FROM Crime ORDER BY date DESC")
        crimes = cursor.fetchall()
        cursor.close()

    if request.method == "POST":
        name     = request.form.get("name", "").strip()
        age      = request.form.get("age", "").strip()
        crime_id = request.form.get("crime_id", "").strip()

        if not all([name, age, crime_id]):
            flash("Please fill in all required fields.", "error")
            return render_template("add_victim.html", crimes=crimes)

        if conn:
            try:
                cursor = conn.cursor()
                cursor.execute(
                    "INSERT INTO Victim (name, age, crime_id) VALUES (%s, %s, %s)",
                    (name, int(age), int(crime_id))
                )
                conn.commit()
                flash("Victim record added successfully!", "success")
                return redirect(url_for("view_victims"))
            except Error as e:
                conn.rollback()
                flash(f"Database error: {e}", "error")
            finally:
                cursor.close()
                conn.close()

    if conn:
        conn.close()
    return render_template("add_victim.html", crimes=crimes)


# ─────────────────────────────────────────────
# View Officers
# ─────────────────────────────────────────────
@app.route("/officers")
def view_officers():
    conn = get_db_connection()
    officers = []
    if conn:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT
                po.officer_id,
                po.name,
                po.officer_rank,
                # po.badge_no,
                COUNT(i.crime_id) AS cases_assigned
            FROM police_officer po
            LEFT JOIN Investigation i ON po.officer_id = i.officer_id
            GROUP BY po.officer_id
            ORDER BY po.name
        """)
        officers = cursor.fetchall()
        cursor.close()
        conn.close()
    return render_template("view_officers.html", officers=officers)


# ─────────────────────────────────────────────
# Add Officer
# ─────────────────────────────────────────────
@app.route("/add_officer", methods=["GET", "POST"])
def add_officer():
    if request.method == "POST":
        name     = request.form.get("name", "").strip()
        rank     = request.form.get("rank", "").strip()
        # badge_no = request.form.get("badge_no", "").strip()

        if not all([name, rank]):
            flash("Please fill in all required fields.", "error")
            return render_template("add_officer.html")

        conn = get_db_connection()
        if conn:
            try:
                cursor = conn.cursor()
                cursor.execute(
                    "INSERT INTO police_officer (name, officer_rank) VALUES (%s, %s)",
                    (name, rank)
                )
                conn.commit()
                flash("Officer record added successfully!", "success")
                return redirect(url_for("view_officers"))
            except Error as e:
                conn.rollback()
                flash(f"Database error: {e}", "error")
            finally:
                cursor.close()
                conn.close()

    return render_template("add_officer.html")


# ─────────────────────────────────────────────
# Run App
# ─────────────────────────────────────────────
if __name__ == "__main__":
    app.run(debug=True, port=5000)
