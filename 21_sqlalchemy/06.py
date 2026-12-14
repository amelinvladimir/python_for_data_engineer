# В SQLAlchemy можно использовать явное управление транзакциями через begin()

from sqlalchemy import create_engine, text

engine = create_engine(
    "postgresql+psycopg://postgres:mysecretpassword@localhost:4001/postgres"
)

with engine.begin() as conn:
    conn.execute(
        text("""
            UPDATE actor 
            SET first_name = :first_name
            WHERE actor_id = :actor_id
        """),
        {
            "first_name": "Peter",
            "actor_id": "100"
        }
    )

    conn.execute(
            text("""
                UPDATE actor 
                SET first_name = :first_name
                WHERE actor_id = :actor_id
            """),
            {
                "first_name": "Ivan",
                "actor_id": "101"
            }
        )


# Что происходит?
# - При успешном завершении блока транзакция фиксируется.
# - Если внутри блока возникает исключение, транзакция откатывается.

# Это удобно: не нужно вручную вызывать commit() и rollback() в каждом сценарии.