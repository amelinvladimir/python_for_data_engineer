# Установка драйвера PostgreSQL
# В качестве основного драйвера будем использовать Psycopg 3.

# pip install "psycopg[binary]"

# Импорт:
import psycopg

# Почему Psycopg 3:
# - поддерживает современный Python;
# - реализует DB-API 2.0;
# - поддерживает параметры запросов;
# - позволяет управлять транзакциями;
# - предоставляет синхронный и асинхронный API.

# Для подключения нужно знать:
# Параметр	Значение
# host	    Адрес сервера
# port	    Порт PostgreSQL, обычно 5432
# dbname	Название базы данных
# user	    Пользователь
# password	Пароль

# Запуск БД
# docker run --name dbt-course-postgres -e POSTGRES_PASSWORD=mysecretpassword -p 4001:5432 -d amelinvd/dbt_course_postgres_db_multiplatform

conn = psycopg.connect(
    host="localhost",
    port=4001,
    dbname="postgres",
    user="postgres",
    password="mysecretpassword"
)