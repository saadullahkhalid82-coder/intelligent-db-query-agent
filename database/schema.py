import sqlite3


def get_schema_description() -> str:
    schema = []

    with sqlite3.connect("company.db") as conn:
        cursor = conn.cursor()

        for table in ["departments", "employees", "salaries", "projects"]:
            cursor.execute(f"PRAGMA table_info({table})")
            columns = cursor.fetchall()

            schema.append(f"Table {table}:")
            for col in columns:
                schema.append(f"  - {col[1]} ({col[2]})")

    return "\n".join(schema)
