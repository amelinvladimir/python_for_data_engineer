# Нельзя использовать параметры для динамического задания имен таблиц или столбцов

import os
import psycopg
import dotenv

dotenv.load_dotenv()

query = """
    select * from %s
"""

with psycopg.connect(
    host=os.environ["PG_HOST"],
    port=os.environ.get("PG_PORT", "5432"),
    dbname=os.environ["PG_DATABASE"],
    user=os.environ["PG_USER"],
    password=os.environ["PG_PASSWORD"]
) as conn:

    with conn.cursor() as cursor:
        cursor.execute(query, ("public.actor", ))
        print(cursor.fetchone())

# Параметры предназначены для значений, а не для идентификаторов SQL