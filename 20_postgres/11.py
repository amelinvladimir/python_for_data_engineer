# В одной транзакции выполняем 2 операции
import os
import psycopg
import dotenv

dotenv.load_dotenv()

table_name = "actor"

query_rental = """
INSERT INTO rental (
    rental_date,
    inventory_id,
    customer_id,
    return_date,
    staff_id
)
VALUES (
    CURRENT_TIMESTAMP,
    1,                  -- ID экземпляра фильма
    1,                  -- ID клиента
    NULL,               -- Дата возврата (пока не возвращён)
    1                   -- ID сотрудника
)
RETURNING rental_id;
"""

query_payment = """
    INSERT INTO payment (
    customer_id,
    staff_id,
    rental_id,
    amount,
    payment_date
)
VALUES (
    1,                  -- ID клиента
    1,                  -- ID сотрудника
    %s,              -- Здесь нужно подставить rental_id
    4.99,               -- Сумма платежа
    CURRENT_TIMESTAMP
)
RETURNING payment_id, rental_id, amount
"""

with psycopg.connect(
    host=os.environ["PG_HOST"],
    port=os.environ.get("PG_PORT", "5432"),
    dbname=os.environ["PG_DATABASE"],
    user=os.environ["PG_USER"],
    password=os.environ["PG_PASSWORD"]
) as conn:

    with conn.cursor() as cursor:
        cursor.execute(query_rental)
        rental_row = cursor.fetchone()
        rental_id = rental_row[0]

        print(rental_id)

        cursor.execute(query_payment, (rental_id, ))
        payment_row = cursor.fetchone()
        print(f"{payment_row[0]} {payment_row[1]} {payment_row[2]}")

# Если исключение возникнет внутри блока with conn:, транзакция будет отменена.

# Если всё выполнится успешно, транзакция будет зафиксирована



# Явное управление:
# conn.commit()
# conn.rollback()

# - commit() — зафиксировать изменения.
# - rollback() — отменить изменения текущей транзакции.



# Для некоторых сценариев можно включить autocommit:
conn = psycopg.connect(
    host=os.environ["PG_HOST"],
    port=os.environ.get("PG_PORT", "5432"),
    dbname=os.environ["PG_DATABASE"],
    user=os.environ["PG_USER"],
    password=os.environ["PG_PASSWORD"],
    autocommit=True
)
# В этом режиме отдельные команды фиксируются автоматически.