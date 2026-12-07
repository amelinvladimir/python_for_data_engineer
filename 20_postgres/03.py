# После подключения обычно используются два основных объекта:
# - Connection — соединение с базой данных.
# - Cursor — объект для выполнения SQL-запросов и получения результатов.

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
cursor.execute("SELECT 1")

result = cursor.fetchone()

print(result)

cursor.close()
conn.close()