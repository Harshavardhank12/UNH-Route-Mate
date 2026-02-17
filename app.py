from flask import Flask
import sqlite3

app = Flask(__name__)

DATABASE = "routemate.db"


def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    return conn


@app.route("/")
def home():
    return "Welcome to Routemate."


@app.route("/db-test")
def db_test():
    try:
        conn = get_db_connection()
        conn.close()
        return "Database connection successful."
    except sqlite3.Error as e:
        return f"Database connection failed: {e}"


if __name__ == "__main__":
    app.run(debug=True)
