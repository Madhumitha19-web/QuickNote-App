
from flask import Flask, render_template, request, jsonify
import sqlite3

app = Flask(__name__)

def create_table():
    conn = sqlite3.connect("notes.db")
    conn.execute("""
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            content TEXT
        )
    """)
    conn.close()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/save", methods=["POST"])
def save_note():
    data = request.get_json()
    note = data["content"]

    conn = sqlite3.connect("notes.db")
    conn.execute("INSERT INTO notes (content) VALUES (?)", (note,))
    conn.commit()
    conn.close()

    return jsonify({"message": "Note saved!"})

@app.route("/notes")
def get_notes():
    conn = sqlite3.connect("notes.db")
    notes = conn.execute("SELECT * FROM notes").fetchall()
    conn.close()
    return jsonify(notes)

if __name__ == "__main__":
    create_table()
    app.run(debug=True)
