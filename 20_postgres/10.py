# Для динамических имён в Psycopg есть специальный механизм
import os
import psycopg
from psycopg import sql
import dotenv

dotenv.load_dotenv()

table_name = "actor"

query = sql.SQL("""
    select * from {}
""").format(
    sql.Identifier(table_name)
)

with psycopg.connect(
    host=os.environ["PG_HOST"],
    port=os.environ.get("PG_PORT", "5432"),
    dbname=os.environ["PG_DATABASE"],
    user=os.environ["PG_USER"],
    password=os.environ["PG_PASSWORD"]
) as conn:

    with conn.cursor() as cursor:
        cursor.execute(query)
        print(cursor.fetchall())

# Для большинства аналитических задач имена таблиц лучше заранее определять в коде 
# или разрешать только из ограниченного списка