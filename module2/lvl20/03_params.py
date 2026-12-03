import psycopg

from config import DB_URI

with psycopg.connect(DB_URI) as conn:
    cur = conn.cursor()

    user_input = "O'Connor"
    cur.execute("SELECT * FROM users WHERE name = %s", (user_input,))
    print(cur.fetchall())

    cur.execute("INSERT INTO users (name, age) VALUES (%s, %s)", ("Alice", 30))
    print("Вставлено рядків:", cur.rowcount)

    # Іменовані параметри: зручно, коли їх багато
    cur.execute(
        "SELECT title, length FROM film WHERE length > %(min)s AND rating = %(rating)s ORDER BY length DESC, title LIMIT 3",
        {"rating": "R", "min": 150},
    )
    print(cur.fetchall())

    # LIKE: знак % іде в параметр, а не в SQL
    pattern = "%dinosaur%"
    cur.execute("SELECT title FROM film WHERE title ILIKE %s ORDER BY title", (pattern,))
    print(cur.fetchall())

    # Багато рядків одним викликом
    cur.executemany("INSERT INTO users (name, age) VALUES (%s, %s)", [("Bob", 20), ("Eve", 35)])
    print("Усього users:", conn.execute("SELECT COUNT(*) FROM users").fetchone()[0])

# Типові помилки (розкоментувати по одній):
# cur.execute("SELECT * FROM users WHERE name = %s", ("Alice"))      # TypeError: ... got str  (немає коми)
# cur.execute("SELECT * FROM users WHERE name = '%s'", ("Alice",))   # IndeterminateDatatype: лапки навколо %s
# cur.execute("SELECT * FROM users WHERE name LIKE 'A%' AND age > %s", (1,))  # ProgrammingError: % у тексті запиту
# cur.execute("SELECT * FROM %s", ("users",))                        # SyntaxError: назву таблиці так не передати
