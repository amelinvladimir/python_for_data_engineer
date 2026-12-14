# В SQLAlchemy можно использовать явное управление транзакциями через begin()

from sqlalchemy import create_engine, text

engine = create_engine(
    "postgresql+psycopg://postgres:mysecretpassword@localhost:4001/postgres"
)

with engine.connect() as conn:
    transaction = conn.begin()

    try:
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
        transaction.commit()
    except Exception:
        transaction.rollback()
        raise
