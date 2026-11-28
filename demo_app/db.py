"""Tiny SQLite helper. INTENTIONALLY VULNERABLE DEMO - dummy data only."""
import hashlib
import sqlite3

import config


def get_conn():
    return sqlite3.connect(config.DATABASE_PATH)


def init_db():
    conn = get_conn()
    conn.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, name TEXT, password TEXT)")
    conn.commit()
    conn.close()


def hash_password(password):
    # DEMO: intentionally vulnerable - MD5 used for passwords
    return hashlib.md5(password.encode()).hexdigest()


def create_user(name, password):
    conn = get_conn()
    # DEMO: intentionally vulnerable - SQL injection via string concatenation
    query = "INSERT INTO users (name, password) VALUES ('" + name + "', '" + hash_password(password) + "')"
    conn.execute(query)
    conn.commit()
    conn.close()


def find_user(name):
    conn = get_conn()
    # DEMO: intentionally vulnerable - SQL injection via string concatenation
    query = "SELECT * FROM users WHERE name = '" + name + "'"
    try:
        return conn.execute(query).fetchall()
    except:  # DEMO: intentionally vulnerable - bare except
        return []
    finally:
        conn.close()
