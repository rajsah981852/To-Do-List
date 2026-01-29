from flask import Flask, render_template, request, jsonify
import sqlite3
import os

app = Flask(__name__)
DB_NAME = "database.db"


# ---------- DATABASE INIT ----------
def get_db():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            task TEXT,
            status TEXT
        )
    """)
    conn.commit()
    conn.close()


init_db()   # ← ye line sabse important hai (DB create karegi)


# ---------- ROUTES ----------
@app.route("/")
def index():
    return render_template("index.html")


@app.route("/tasks")
def get_tasks():
    conn = get_db()
    rows = conn.execute("SELECT * FROM tasks").fetchall()
    conn.close()
    return jsonify([dict(r) for r in rows])


@app.route("/add", methods=["POST"])
def add_task():
    data = request.json
    conn = get_db()
    conn.execute(
        "INSERT INTO tasks (name, task, status) VALUES (?, ?, ?)",
        (data["name"], data["task"], "Pending")
    )
    conn.commit()
    conn.close()
    return jsonify({"message": "Task Added"})


@app.route("/done/<int:id>", methods=["POST"])
def mark_done(id):
    conn = get_db()
    conn.execute("UPDATE tasks SET status='Done' WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return jsonify({"message": "Marked Done"})


@app.route("/delete/<int:id>", methods=["POST"])
def delete_task(id):
    conn = get_db()
    conn.execute("DELETE FROM tasks WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return jsonify({"message": "Deleted"})


if __name__ == "__main__":
    app.run(debug=True)
