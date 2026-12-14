from sqlalchemy import create_engine, text

engine = create_engine(
    "postgresql+psycopg://postgres:mysecretpassword@localhost:4001/postgres"
)

# Получаем все строки из таблицы

with engine.connect() as conn:
    result = conn.execute(
        text("SELECT * FROM actor")
    )

    print(result.fetchall())


# Разница между Engine и Connection:
# Engine	                                    Connection
# Управляет подключениями	                    Представляет конкретное соединение
# Может использовать пул соединений	            Используется для выполнения операций
# Обычно создаётся один раз на приложение	    Получается по мере необходимости
# Не равен физическому подключению	            Работает с конкретным подключением

# Важное правило: не нужно создавать новый Engine перед каждым SQL-запросом. Обычно его создают один раз и переиспользуют.