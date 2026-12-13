import os
import psycopg
from dotenv import load_dotenv

load_dotenv()
url = os.getenv("DATABASE_URL")

with psycopg.connect(url) as conn:
    row = conn.execute("SELECT * FROM employees WHERE emp_id = 'E102'").fetchone()
    print(row)