import asyncio
import time

import psycopg

from config import DB_URI


async def slow_query(i):
    async with await psycopg.AsyncConnection.connect(DB_URI) as aconn:
        async with aconn.cursor() as acur:
            await acur.execute("SELECT * FROM visits")
            await acur.fetchone()
            
            
async def main():
    start = time.perf_counter()
    for i in range(30):
        await slow_query(i)
    print(f"По черзі: {time.perf_counter() - start:.1f} с")

    start = time.perf_counter()
    await asyncio.gather(*(slow_query(i) for i in range(30)))
    print(f"Разом: {time.perf_counter() - start:.1f} с")

            
asyncio.run(main(), loop_factory=asyncio.SelectorEventLoop)