import time

import psycopg

from config import DB_URI


# with psycopg.connect(DB_URI) as conn:
#     with conn.cursor() as cur:
#         start = time.time()
#         cur.execute("SELECT * FROM visits LIMIT 1000000")
        
#         data = cur.fetchall()
#         print(data[777777])
#         print(f"{time.time()-start}s")
        
        
with psycopg.connect(DB_URI) as conn:
    with conn.cursor() as cur:
        cur.execute("SELECT title, rental_rate FROM film ORDER BY film_id LIMIT 5")
        first_row = cur.fetchone()
        print(first_row)                    # ('ACADEMY DINOSAUR', Decimal('0.99')) - Decimal, не float
        print(cur.fetchmany(2))
        print(cur.fetchall())               # що лишилося: 2 рядки
        print(cur.fetchone())               # None: рядки закінчились

        cur.execute("SELECT title FROM film ORDER BY film_id")
        for record in cur:                  # зручно, але весь результат уже в пам'яті
            pass
        print("Останній:", record[0])
        
    with conn.cursor(name="all_rentals") as cur:
        cur.itersize = 1000                 # скільки рядків тягнути за раз
        cur.execute("SELECT rental_id FROM rental")
        count = sum(1 for _ in cur)
        print("Оренд:", count)
