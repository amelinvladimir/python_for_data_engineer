# Важно: в реальном проекте пароль не стоит хранить непосредственно в исходном коде. 
# Лучше использовать переменные окружения, секреты оркестратора или менеджер секретов.

# pip install dotenv 

import os
import psycopg
import dotenv

dotenv.load_dotenv()

conn = psycopg.connect(
    host=os.environ["PG_HOST"],
    port=os.environ.get("PG_PORT", "5432"),
    dbname=os.environ["PG_DATABASE"],
    user=os.environ["PG_USER"],
    password=os.environ["PG_PASSWORD"]
)