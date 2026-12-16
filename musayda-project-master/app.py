import os
import sqlite3

from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)
DB_PATH = os.environ.get("MUSAYDA_DB", os.path.join(app.root_path, "musayda.db"))


def get_db():
    db = sqlite3.connect(DB_PATH)
    db.row_factory = sqlite3.Row
    db.execute(
        """CREATE TABLE IF NOT EXISTS stories (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            phone TEXT NOT NULL,
            story TEXT NOT NULL
        )"""
    )
    return db


@app.route("/")
def home_page():
    return render_template("index.html")


@app.route("/form")
def form_page():
    return render_template("form.html")


@app.route("/charitries")
def charitries_page():
    return render_template("charitries.html")


@app.route("/form_posts", methods=["POST"])
def form_posts():
    values = [
        request.form.get(field, "").strip()
        for field in ("name", "Email", "phone_number", "msg")
    ]
    if not all(values):
        return render_template("form.html", error="Please fill in all the fields."), 400

    db = get_db()
    with db:
        db.execute(
            "INSERT INTO stories (name, email, phone, story) VALUES (?, ?, ?, ?)",
            values,
        )
    db.close()
    return redirect(url_for("display"))


@app.route("/display_stories")
def display():
    # Email and phone are private, so the public page gets the name and story only.
    db = get_db()
    stories = db.execute("SELECT name, story FROM stories ORDER BY id DESC").fetchall()
    db.close()
    return render_template("view.html", stories=stories)


if __name__ == "__main__":
    app.run(port=5555)
