import psycopg
from psycopg.rows import DictRow, dict_row

from config import DB_URI

def search_films(conn: psycopg.Connection[DictRow], text: str, limit: int = 20) -> dict:
    if limit < 1:
        limit = 1
        
    return conn.execute(f"""
        SELECT f.title, f.length, f.rental_rate, COUNT(i) as copies
        FROM film f
            JOIN inventory i ON f.film_id = i.film_id
        WHERE f.title ILIKE %s
        GROUP BY f.film_id
        ORDER BY f.title
        LIMIT {limit}
        
        """, (f"%{text}%",)
    ).fetchall()


def main():
    with psycopg.connect(DB_URI, row_factory=dict_row) as conn:
        while True:
            user_input = input("Введіть фільм: ")
            films = search_films(conn, user_input)
            
            print("Результати: " if films else "Фільми не знайдені")
            
            for idx, film in enumerate(films, start=1):
                print(f"{idx}. {film["title"]} | {film["length"]}хв | ${film["rental_rate"]} | К-сть копій: {film["copies"]}шт")
            print()
        
    
    
if __name__ == "__main__":
    main()