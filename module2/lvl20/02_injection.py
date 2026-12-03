import psycopg

from config import DB_URI


def reset_users():
    with psycopg.connect(DB_URI) as conn:
        conn.execute("DROP TABLE IF EXISTS users")
        conn.execute("CREATE TABLE users (id SERIAL PRIMARY KEY, name TEXT NOT NULL, age INT)")
        conn.execute("INSERT INTO users (name, age) VALUES ('admin', 40), ('O''Connor', 25)")

reset_users()

with psycopg.connect(DB_URI) as conn:
    user_input = "x' OR '1'='1"
    print("f-рядок:", conn.execute(f"SELECT name FROM users WHERE name = '{user_input}'").fetchall())
    print("%s      :", conn.execute("SELECT name FROM users WHERE name = %s", (user_input,)).fetchall())
    