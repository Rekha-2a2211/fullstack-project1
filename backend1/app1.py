
from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3
from models1 import init_db1

app1 = Flask(__name__)
CORS(app1)

init_db1()

def convert_student1(row):
    return {
        "id": row[0],
        "name": row[1],
        "age": row[2],
        "course": row[3],
        "email": row[4]
    }

@app1.route("/students1", methods=["GET"])
def get_students1():
    conn = sqlite3.connect("database1.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students1")
    rows = cursor.fetchall()
    conn.close()

    students1 = [convert_student1(row) for row in rows]
    return jsonify(students1)

@app1.route("/students1", methods=["POST"])
def add_student1():
    data = request.json

    conn = sqlite3.connect("database1.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO students1 (name, age, course, email) VALUES (?, ?, ?, ?)",
        (data["name"], data["age"], data["course"], data["email"])
    )

    conn.commit()
    conn.close()

    return jsonify({"message": "Student added successfully1"})

@app1.route("/students1/<int:id>", methods=["DELETE"])
def delete_student1(id):
    conn = sqlite3.connect("database1.db")
    cursor = conn.cursor()

    cursor.execute("DELETE FROM students1 WHERE id = ?", (id,))
    conn.commit()
    conn.close()

    return jsonify({"message": "Student deleted successfully1"})

if __name__ == "__main__":
    app1.run(debug=True)

