from flask import Flask, request, jsonify, render_template # type: ignore
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash # type: ignore

app = Flask(__name__)

DATABASE = "users_secure.db"


def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def setup_database():

    conn = get_db()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL
        )
    """)

    existing = conn.execute(
        "SELECT id FROM users WHERE username = ?",
        ("student",)
    ).fetchone()

    if not existing:

        password_hash = generate_password_hash(
            "Password123"
        )

        conn.execute(
            """
            INSERT INTO users
            (username, password_hash)
            VALUES (?, ?)
            """,
            ("student", password_hash)
        )

    conn.commit()
    conn.close()


@app.route("/")
def home():

    return """
    <h1>Secure Login Demo</h1>

    <form action="/login" method="post">

        <input
            name="username"
            placeholder="Username"
            required
        >

        <input
            name="password"
            type="password"
            placeholder="Password"
            required
        >

        <button type="submit">
            Login
        </button>

    </form>

    <br>

    <form action="/search">

        <input
            name="q"
            placeholder="Search"
        >

        <button type="submit">
            Search
        </button>

    </form>
    """


@app.route("/login", methods=["POST"])
def login():

    username = request.form.get(
        "username",
        ""
    ).strip()

    password = request.form.get(
        "password",
        ""
    )

    if not username or not password:

        return jsonify({
            "message": "Username and password are required"
        }), 400

    conn = get_db()

    # Parameterized query
    user = conn.execute(
        """
        SELECT *
        FROM users
        WHERE username = ?
        """,
        (username,)
    ).fetchone()

    conn.close()

    if user and check_password_hash(
        user["password_hash"],
        password
    ):

        return jsonify({
            "message": "Login successful"
        })

    return jsonify({
        "message": "Invalid credentials"
    }), 401


@app.route("/search")

def search():

    term = request.args.get("q", "")

    return render_template(
        "search.html",
        term=term
    )


if __name__ == "__main__":

    setup_database()

    # Debug disabled
    app.run(
        debug=False
    )