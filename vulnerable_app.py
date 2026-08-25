from flask import Flask, request, jsonify # type: ignore
import sqlite3
import hashlib

app = Flask(__name__)

DATABASE = "users.db"


def get_db():
    return sqlite3.connect(DATABASE)


def setup_database():
    conn = get_db()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT,
            password TEXT
        )
    """)

    existing = conn.execute(
        "SELECT * FROM users WHERE username = 'student'"
    ).fetchone()

    if not existing:
        password_hash = hashlib.md5(
            "Password123".encode()
        ).hexdigest()

        conn.execute(
            "INSERT INTO users (username, password) VALUES (?, ?)",
            ("student", password_hash)
        )

    conn.commit()
    conn.close()


@app.route("/")
def home():
    return """
    <h1>Vulnerable Login Demo</h1>

    <form action="/login" method="post">
        <input name="username" placeholder="Username">
        <input name="password" type="password" placeholder="Password">
        <button type="submit">Login</button>
    </form>

    <br>

    <form action="/search">
        <input name="q" placeholder="Search">
        <button type="submit">Search</button>
    </form>
    """


@app.route("/login", methods=["POST"])
def login():

    username = request.form.get("username", "")
    password = request.form.get("password", "")

    password_hash = hashlib.md5(
        password.encode()
    ).hexdigest()

    conn = get_db()

    # Vulnerable SQL query
    query = (
        "SELECT * FROM users WHERE username = '"
        + username
        + "' AND password = '"
        + password_hash
        + "'"
    )

    user = conn.execute(query).fetchone()

    conn.close()

    if user:
        return jsonify({
            "message": "Login successful"
        })

    return jsonify({
        "message": "Invalid credentials"
    }), 401


@app.route("/search")
def search():

    term = request.args.get("q", "")

    # Vulnerable direct HTML construction
    return f"""
    <h1>Search Results</h1>
    <p>You searched for: {term}</p>
    """


@app.route("/debug")
def debug():

    # Information exposure
    conn = get_db()

    users = conn.execute(
        "SELECT username, password FROM users"
    ).fetchall()

    conn.close()

    return jsonify({
        "debug": True,
        "users": users
    })


if __name__ == "__main__":

    setup_database()

    # Debug mode intentionally enabled for review
    app.run(
        debug=True
    )