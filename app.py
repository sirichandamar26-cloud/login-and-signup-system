import sqlite3
from flask import Flask, render_template, request, redirect, url_for, flash
from database import init_db, get_db_connection
from werkzeug.security import generate_password_hash

app = Flask(__name__)
app.secret_key = "development-secret-key"

init_db()

@app.route("/")
def home():
    return render_template("signup.html")

@app.route("/signup", methods=["POST"])
def signup():

    username = request.form["username"]
    email = request.form["email"]
    password = request.form["password"]

    if len(password) < 8:
        flash("Password must contain at least 8 characters")
        return redirect(url_for("home"))

    hashed_password = generate_password_hash(password)

    connection = get_db_connection()

    try:
        connection.execute(
            "INSERT INTO users (username, email, password) VALUES (?, ?, ?)",
            (username, email, hashed_password)
        )

        connection.commit()
        flash("Signup successful!")

    except Exception:
        flash("Email already registered!")

    finally:
        connection.close()

    return redirect(url_for("home"))

@app.route("/login")
def login():
    return render_template("login.html")

if __name__ == "__main__":
    app.run(debug=True)