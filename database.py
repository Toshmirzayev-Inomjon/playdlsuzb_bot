import sqlite3
from datetime import datetime

DB_NAME = "users.db"

def get_conn():
    return sqlite3.connect(DB_NAME)

def init_db():
    con = get_conn()
    cur = con.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER UNIQUE,
        username TEXT,
        fullname TEXT,
        joined_at TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS donats (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        category TEXT,
        title TEXT,
        description TEXT,
        image_path TEXT,
        created_at TEXT
    )
    """)

    con.commit()
    con.close()

def add_user(user_id: int, username: str, fullname: str):
    con = get_conn()
    cur = con.cursor()
    cur.execute("SELECT user_id FROM users WHERE user_id=?", (user_id,))
    if not cur.fetchone():
        cur.execute(
            "INSERT INTO users (user_id, username, fullname, joined_at) VALUES (?,?,?,?)",
            (user_id, username, fullname, datetime.now().strftime("%Y-%m-%d"))
        )
        con.commit()
        con.close()
        return True
    con.close()
    return False

def get_users():
    con = get_conn()
    cur = con.cursor()
    cur.execute("SELECT user_id FROM users")
    rows = cur.fetchall()
    con.close()
    return [r[0] for r in rows]

def users_count():
    con = get_conn()
    cur = con.cursor()
    cur.execute("SELECT COUNT(*) FROM users")
    c = cur.fetchone()[0]
    con.close()
    return c

def today_users():
    today = datetime.now().strftime("%Y-%m-%d")
    con = get_conn()
    cur = con.cursor()
    cur.execute("SELECT fullname, username, user_id FROM users WHERE joined_at=?", (today,))
    rows = cur.fetchall()
    con.close()
    return rows

def add_donat(category: str, title: str, description: str, image_path: str | None):
    con = get_conn()
    cur = con.cursor()
    cur.execute(
        "INSERT INTO donats (category, title, description, image_path, created_at) VALUES (?,?,?,?,?)",
        (category, title, description, image_path, datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    )
    con.commit()
    con.close()

def get_latest_donat_by_category(category: str):
    con = get_conn()
    cur = con.cursor()
    cur.execute(
        "SELECT title, description, image_path FROM donats WHERE category=? ORDER BY id DESC LIMIT 1",
        (category,)
    )
    row = cur.fetchone()
    con.close()
    return row
