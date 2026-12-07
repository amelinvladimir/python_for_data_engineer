# Разберём основные методы Cursor.
# Метод	        Назначение
# execute()	    Выполнить SQL-запрос
# executemany()	Выполнить запрос для нескольких наборов параметров
# fetchone()	Получить одну строку
# fetchmany()	Получить несколько строк
# fetchall()	Получить все оставшиеся строки
# close()	    Закрыть курсор

# Например, получим всех актеров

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

cursor.execute("""
    SELECT * FROM public.actor
""")

rows = cursor.fetchall()

for row in rows:
    print(row)

cursor.close()
conn.close()