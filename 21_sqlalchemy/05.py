# Можно передавать несколько параметров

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
                and first_name = :first_name
        """),
        {
            "last_name": "Akroyd",
            "first_name": "Christian"
        }
    )

    for row in result:
        print(row)
