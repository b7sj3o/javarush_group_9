import psycopg

from config import DB_URI


def names():
    with psycopg.connect(DB_URI) as conn:
        return [r[0] for r in conn.execute("SELECT name FROM users WHERE name LIKE 'Bob%%' ORDER BY id")]



with psycopg.connect(DB_URI) as conn:
    print(conn.execute("DELETE FROM users WHERE name LIKE 'Bob%%'").rowcount)


with psycopg.connect(DB_URI) as conn:
    conn.execute("INSERT INTO users (name) VALUES (%s)", ("Bob_with",))

conn = psycopg.connect(DB_URI)
conn.execute("INSERT INTO users (name) VALUES (%s)", ("Bob_close",))
conn.close()

try:
    with psycopg.connect(DB_URI) as conn:
        conn.execute("INSERT INTO users (name) VALUES (%s)", ("Bob_error",))
        raise ValueError("щось пішло не так")
except ValueError:
    pass

print(names())