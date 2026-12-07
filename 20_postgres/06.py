# Контекстные менеджеры
# В Python удобно использовать with, чтобы корректно управлять ресурсами.

import os
import psycopg
import dotenv

dotenv.load_dotenv()


# В Psycopg выход из блока with conn: завершает транзакцию: 
# при успешном завершении выполняется commit, при исключении — rollback.

with psycopg.connect(
    host=os.environ["PG_HOST"],
    port=os.environ.get("PG_PORT", "5432"),
    dbname=os.environ["PG_DATABASE"],
    user=os.environ["PG_USER"],
    password=os.environ["PG_PASSWORD"]
) as conn:

    # with conn.cursor() закрывает курсор, но не закрывает соединение.
    with conn.cursor() as cursor:

        cursor.execute("""
            SELECT * FROM public.actor
        """)

        row = cursor.fetchone()
        print(row)