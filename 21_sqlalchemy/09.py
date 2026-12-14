# Запись DataFrame в PostgreSQL

import pandas as pd
from sqlalchemy import create_engine, text

result = pd.DataFrame({
    "customer_id": [101, 102, 103],
    "total_revenue": [5000, 3200, 7100]
})

engine = create_engine(
    "postgresql+psycopg://postgres:mysecretpassword@localhost:4001/postgres"
)

result.to_sql(
    name = "customer_revenue", 
    con=engine,
    if_exists="replace",
    index=False
)

# Когда приложение завершает работу, можно освободить ресурсы Engine
engine.dispose()