def suggest_optimizations(sql: str) -> list[str]:
    suggestions = []
    sql_upper = sql.upper()

   
    if "SELECT *" in sql_upper:
        suggestions.append(
            "Avoid SELECT *. Fetch only required columns."
        )

    if "JOIN" in sql_upper and "WHERE" not in sql_upper:
        suggestions.append(
            "Consider indexing foreign key columns used in JOIN conditions."
        )

    if "GROUP BY" in sql_upper and "WHERE" not in sql_upper:
        suggestions.append(
            "Consider adding a WHERE clause to reduce rows before aggregation."
        )

    return []
