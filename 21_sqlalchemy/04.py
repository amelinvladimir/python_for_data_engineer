# Выполнение параметризованных запросов

from sqlalchemy import create_engine, text

engine = create_engine(
    "postgresql+psycopg://postgres:mysecretpassword@localhost:4001/postgres"
)

with engine.connect() as conn:
    result = conn.execute(
        text("""
            SELECT actor_id, first_name
            FROM actor
            WHERE last_name = :last_name
        """),
        {"last_name": "Akroyd"}
    )

    for row in result:
        print(row)

# Обратите внимание на отличие от Psycopg:
# - в Psycopg параметры в запросе обозначаются %s;
# - в SQLAlchemy text() используется именованный синтаксис :customer_id.

# SQLAlchemy сам передаёт значения драйверу как параметры. Это безопаснее, чем формировать запрос через f-строки.