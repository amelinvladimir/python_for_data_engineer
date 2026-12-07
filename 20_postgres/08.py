# Правильный вариант — использовать параметры драйвера:

import os
import psycopg
import dotenv

dotenv.load_dotenv()

actor_id = input()
actor_name = input()

# Обратите внимание: в Psycopg 3 используется %s независимо от типа значения
query1 = f"""
    select * from public.actor where actor_id = %s
"""

query2 = f"""
    select * from public.actor where actor_id = %s and last_name = %s
"""

with psycopg.connect(
    host=os.environ["PG_HOST"],
    port=os.environ.get("PG_PORT", "5432"),
    dbname=os.environ["PG_DATABASE"],
    user=os.environ["PG_USER"],
    password=os.environ["PG_PASSWORD"]
) as conn:

    with conn.cursor() as cursor:
        cursor.execute(query1, (actor_id, ))
        print(cursor.fetchone())

        cursor.execute(query2, (actor_id, actor_name))
        print(cursor.fetchone())

# Важно: нельзя подставлять параметры через f-строки, конкатенацию или % Python-форматирования.
# Параметры передаются отдельно от SQL-текста, а драйвер сам корректно обрабатывает значения.