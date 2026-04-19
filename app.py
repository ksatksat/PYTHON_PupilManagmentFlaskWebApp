from flask import Flask, request, jsonify, render_template
import sqlite3
import os

app = Flask(__name__)
DB_PATH = "pupils.db"

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS pupils (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                first_name TEXT NOT NULL,
                last_name TEXT NOT NULL,
                age INTEGER NOT NULL,
                date_of_birth TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.commit()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/pupils", methods=["GET"])
def get_pupils():
    with get_db() as conn:
        pupils = conn.execute("SELECT * FROM pupils ORDER BY last_name, first_name").fetchall()
        return jsonify([dict(p) for p in pupils])

@app.route("/api/pupils", methods=["POST"])
def create_pupil():
    data = request.json
    if not all(k in data for k in ["first_name", "last_name", "age", "date_of_birth"]):
        return jsonify({"error": "Missing required fields"}), 400
    with get_db() as conn:
        cur = conn.execute(
            "INSERT INTO pupils (first_name, last_name, age, date_of_birth) VALUES (?, ?, ?, ?)",
            (data["first_name"], data["last_name"], data["age"], data["date_of_birth"])
        )
        conn.commit()
        pupil = conn.execute("SELECT * FROM pupils WHERE id = ?", (cur.lastrowid,)).fetchone()
        return jsonify(dict(pupil)), 201

@app.route("/api/pupils/<int:pupil_id>", methods=["GET"])
def get_pupil(pupil_id):
    with get_db() as conn:
        pupil = conn.execute("SELECT * FROM pupils WHERE id = ?", (pupil_id,)).fetchone()
        if not pupil:
            return jsonify({"error": "Pupil not found"}), 404
        return jsonify(dict(pupil))

@app.route("/api/pupils/<int:pupil_id>", methods=["PUT"])
def update_pupil(pupil_id):
    data = request.json
    with get_db() as conn:
        pupil = conn.execute("SELECT * FROM pupils WHERE id = ?", (pupil_id,)).fetchone()
        if not pupil:
            return jsonify({"error": "Pupil not found"}), 404
        conn.execute(
            "UPDATE pupils SET first_name=?, last_name=?, age=?, date_of_birth=? WHERE id=?",
            (data["first_name"], data["last_name"], data["age"], data["date_of_birth"], pupil_id)
        )
        conn.commit()
        updated = conn.execute("SELECT * FROM pupils WHERE id = ?", (pupil_id,)).fetchone()
        return jsonify(dict(updated))

@app.route("/api/pupils/<int:pupil_id>", methods=["DELETE"])
def delete_pupil(pupil_id):
    with get_db() as conn:
        pupil = conn.execute("SELECT * FROM pupils WHERE id = ?", (pupil_id,)).fetchone()
        if not pupil:
            return jsonify({"error": "Pupil not found"}), 404
        conn.execute("DELETE FROM pupils WHERE id = ?", (pupil_id,))
        conn.commit()
        return jsonify({"message": "Pupil deleted successfully"})

if __name__ == "__main__":
    init_db()
    app.run(debug=True)