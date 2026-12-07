# Параметризованные SQL-запросы

# Одна из важнейших тем при работе с базами данных — безопасная передача параметров.
# Предположим, мы хотим найти заказы конкретного клиента.

# Неправильный вариант:

import os
import psycopg
import dotenv

dotenv.load_dotenv()

actor_id = input()

query = f"""
    select * from public.actor where actor_id = {actor_id}
"""

with psycopg.connect(
    host=os.environ["PG_HOST"],
    port=os.environ.get("PG_PORT", "5432"),
    dbname=os.environ["PG_DATABASE"],
    user=os.environ["PG_USER"],
    password=os.environ["PG_PASSWORD"]
) as conn:

    with conn.cursor() as cursor:
        cursor.execute(query)
        print(cursor.fetchone())


# Почему это плохо?
# Потому что пользовательский ввод напрямую включается в SQL-строку. Это может привести к SQL Injection.
