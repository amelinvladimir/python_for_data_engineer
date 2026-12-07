# Или получаем строки пачками

import os
import psycopg
import dotenv

dotenv.load_dotenv()

conn = psycopg.connect(
    host=os.environ["PG_HOST"],
    port=os.environ.get("PG_PORT", "5432"),
    dbname=os.environ["PG_DATABASE"],
    user=os.environ["PG_USER"],
    password=os.environ["PG_PASSWORD"]
)

cursor = conn.cursor()

sql_query = """
    SELECT * FROM public.actor
"""

cursor.execute(sql_query)

while True:
    rows = cursor.fetchmany(100)
    if len(rows) == 0:
        break
    for row in rows:
        print(row)  

cursor.close()
conn.close()