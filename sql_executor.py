import sqlite3
import pandas as pd

DB_PATH = "database/retail.db"

def execute_query(sql):

    conn = sqlite3.connect(DB_PATH)

    try:
        result = pd.read_sql_query(sql, conn)
    finally:
        conn.close()

    return result