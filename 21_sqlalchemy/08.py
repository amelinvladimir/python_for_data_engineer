# Получение данных в pandas DataFrame
# Теперь соединим SQLAlchemy и pandas.

import pandas as pd
from sqlalchemy import create_engine, text

engine = create_engine(
    "postgresql+psycopg://postgres:mysecretpassword@localhost:4001/postgres"
)

query = text("""
            SELECT actor_id, first_name
            FROM actor
            WHERE 
                first_name like :first_name
        """,
        )

with engine.begin() as conn:
     df = pd.read_sql_query(
        query,
        conn,
        params={"first_name": "%m%"}
    )

print(df.head())

# Метод pd.read_sql_query() позволяет выполнить SQL-запрос и получить результат в виде DataFrame.
# Это очень удобный способ объединить возможности SQL и pandas.