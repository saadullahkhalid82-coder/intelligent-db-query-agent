import sqlite3
from typing import Any


def execute_query(sql: str) -> tuple[list[str], list[tuple[Any, ...]]]:
    with sqlite3.connect("company.db") as conn:
        cursor = conn.cursor()
        cursor.execute(sql)

        rows = cursor.fetchall()
        columns = [desc[0] for desc in cursor.description]

        return columns, rows
