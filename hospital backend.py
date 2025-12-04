from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
from datetime import datetime

app = Flask(__name__)
app.secret_key = "hospital_secret"

# Database setup
def init_db():
    conn = sqlite3.connect('patients.db')
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS patients(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER,
            gender TEXT,
            disease TEXT,
            contact TEXT,
            admission_date TEXT
        )
    ''')
    conn.commit()
    conn.close()

init_db()

# Home Page – View Patients
@app.route('/')
def index():
    conn = sqlite3.connect('patients.db')
    c = conn.cursor()
    c.execute("SELECT * FROM patients")
    patients = c.fetchall()
    conn.close()
    return render_template('index.html', patients=patients)

# Add Patient
@app.route('/add', methods=['GET', 'POST'])
def add_patient():
    if request.method == 'POST':
        name = request.form['name']
        age = request.form['age']
        gender = request.form['gender']
        disease = request.form['disease']
        contact = request.form['contact']
        admission_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        conn = sqlite3.connect('patients.db')
        c = conn.cursor()
        c.execute("INSERT INTO patients (name, age, gender, disease, contact, admission_date) VALUES (?, ?, ?, ?, ?, ?)",
                  (name, age, gender, disease, contact, admission_date))
        conn.commit()
        conn.close()
        flash(f"Patient {name} added successfully!", "success")
        return redirect(url_for('index'))
    return render_template('add_patient.html')

# Update Patient
@app.route('/update/<int:id>', methods=['GET', 'POST'])
def update_patient(id):
    conn = sqlite3.connect('patients.db')
    c = conn.cursor()
    c.execute("SELECT * FROM patients WHERE id = ?", (id,))
    patient = c.fetchone()
    conn.close()

    if request.method == 'POST':
        name = request.form['name']
        age = request.form['age']
        gender = request.form['gender']
        disease = request.form['disease']
        contact = request.form['contact']

        conn = sqlite3.connect('patients.db')
        c = conn.cursor()
        c.execute("UPDATE patients SET name=?, age=?, gender=?, disease=?, contact=? WHERE id=?",
                  (name, age, gender, disease, contact, id))
        conn.commit()
        conn.close()
        flash(f"Patient {name} updated successfully!", "success")
        return redirect(url_for('index'))

    return render_template('update_patient.html', patient=patient)

# Delete Patient
@app.route('/delete/<int:id>')
def delete_patient(id):
    conn = sqlite3.connect('patients.db')
    c = conn.cursor()
    c.execute("DELETE FROM patients WHERE id=?", (id,))
    conn.commit()
    conn.close()
    flash("Patient deleted successfully!", "danger")
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
