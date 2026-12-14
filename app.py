import sqlite3
from flask import Flask, render_template, request, flash, redirect, url_for
from database import init_db, get_db_connection
from werkzeug.security import generate_password_hash, check_password_hash
app = Flask(__name__)
app.secret_key = "development-secret-key"
# Initialize database
init_db()
# ---------------- SIGNUP ----------------
@app.route("/")
def home():
    return render_template("signup.html")
@app.route("/signup", methods=["POST"])
def signup():
    username = request.form["username"].strip()
    email = request.form["email"].strip()
    password = request.form["password"]
    # Validate password
    if len(password) < 8:
        flash("Password must contain at least 8 characters!", "error")
        return redirect(url_for("home"))
    # Hash password
    hashed_password = generate_password_hash(password)
    connection = get_db_connection()
    try:
        connection.execute(
            "INSERT INTO users (username, email, password) VALUES (?, ?, ?)",
            (username, email, hashed_password)
        )
        connection.commit()
        flash("Signup successful! Please login.", "success")

    except sqlite3.IntegrityError:
        flash("Email already registered!", "error")

    except sqlite3.Error:
        flash("A database error occurred!", "error")

    finally:
        connection.close()

    return redirect(url_for("home"))

# ---------------- LOGIN ----------------

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"].strip()
        password = request.form["password"]

        connection = get_db_connection()

        try:
            user = connection.execute(
                "SELECT * FROM users WHERE email = ?",
                (email,)
            ).fetchone()

        finally:
            connection.close()

        # Verify password
        if user and check_password_hash(user["password"], password):
            flash("Login successful!", "success")
        else:
            flash("Invalid email or password!", "error")
        return redirect(url_for("login"))
    return render_template("login.html")

# ---------------- RUN APPLICATION ----------------

if __name__ == "__main__":
    app.run(debug=True)
