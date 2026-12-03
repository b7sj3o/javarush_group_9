import psycopg

from config import DB_URI


with psycopg.connect(DB_URI) as conn:
    with conn.cursor() as cur:
        cur.execute("SELECT title, length FROM film ORDER BY film_id LIMIT 5")
        
        for res in cur:
            print(res[0], res[1])
        
        print()
            
        cur.execute("SELECT COUNT(*) FROM film")
        print("Фільмів:", cur.fetchone()[0])
