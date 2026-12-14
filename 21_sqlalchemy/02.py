from sqlalchemy import create_engine, text

engine = create_engine(
    "postgresql+psycopg://postgres:mysecretpassword@localhost:4001/postgres"
)

# Connection
# Чтобы выполнить SQL-запрос, можно получить соединение из Engine

with engine.connect() as conn:
    result = conn.execute(
        text("SELECT 1")
    )

    print(result.fetchone())