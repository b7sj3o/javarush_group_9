from decimal import Decimal

import psycopg
from psycopg.rows import class_row, dict_row
from pydantic import BaseModel

from config import DB_URI

with psycopg.connect(DB_URI, row_factory=dict_row) as conn:
    with conn.cursor() as cur:
        cur.execute("SELECT title, rental_rate FROM film ORDER BY film_id LIMIT 1")
        row = cur.fetchone()
        print(f"Фільм: {row['title']}, Ціна: {row['rental_rate']}")
        print(row)
        
        
class Film(BaseModel):
    title: str
    rental_rate: Decimal
    length: int
    
    
with psycopg.connect(DB_URI) as conn:
    with conn.cursor(row_factory=class_row(Film)) as cur:
        cur.execute("SELECT title, rental_rate, length FROM film ORDER BY film_id LIMIT 5")
        
        for film in cur:
            print(film.title, film.length, film.rental_rate)