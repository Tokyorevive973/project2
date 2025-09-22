from flask import Flask, request, jsonify, send_from_directory, session, redirect, url_for
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash
import os

app = Flask(__name__)
app.secret_key = "nagyon_titkos_kulcs"  # session miatt kell

# --- Adatbázis inicializálás ---
def init_db():
    conn = sqlite3.connect("adatbazis.db")
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT,
            email TEXT UNIQUE,
            password TEXT
        )
    """)
    conn.commit()
    conn.close()

# --- Regisztráció ---
@app.route("/register", methods=["POST"])
def register():
    data = request.get_json()
    username = data.get("username")
    email = data.get("email")
    password = data.get("password")

    if not username or not email or not password:
        return jsonify({"success": False, "error": "Hiányzó adatok"}), 400

    conn = sqlite3.connect("adatbazis.db")
    c = conn.cursor()
    try:
        c.execute("INSERT INTO users (username, email, password) VALUES (?, ?, ?)",
                  (username, email, generate_password_hash(password)))
        conn.commit()
    except sqlite3.IntegrityError:
        return jsonify({"success": False, "error": "Ez az email már regisztrálva van"}), 400
    finally:
        conn.close()

    session["user"] = username
    return jsonify({"success": True})

# --- Bejelentkezés ---
@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    email = data.get("email")
    password = data.get("password")

    conn = sqlite3.connect("adatbazis.db")
    c = conn.cursor()
    c.execute("SELECT id, username, email, password FROM users WHERE email = ?", (email,))
    user = c.fetchone()
    conn.close()

    if user and check_password_hash(user[3], password):
        session["user"] = user[1]  # felhasználónév session-be
        return jsonify({"success": True})
    return jsonify({"success": False, "error": "Hibás email vagy jelszó"}), 400

# --- Dashboard (védett oldal) ---
@app.route("/dashboard.html")
def dashboard():
    if "user" not in session:
        return redirect(url_for("serve", path="index.html"))
    return send_from_directory(".", "dashboard.html")

# --- Kijelentkezés ---
@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("serve", path="index.html"))

# --- Statikus fájlok kiszolgálása ---
@app.route("/", defaults={"path": "index.html"})
@app.route("/<path:path>")
def serve(path):
    return send_from_directory(".", path)

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
