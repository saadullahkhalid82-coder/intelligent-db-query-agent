from database.schema import get_schema_description
from llm.ollama_client import nl_to_sql
from query.validator import extract_sql, validate_sql
from query.executor import execute_query
from query.optimizer import suggest_optimizations
from visualization.charts import visualize
from query.simple_mapper import simple_query_to_sql


async def intelligent_query_agent(user_query: str) -> None:
    schema = get_schema_description()

    sql = simple_query_to_sql(user_query)

    if sql is None:
        llm_output = await nl_to_sql(user_query, schema)
        sql = extract_sql(llm_output)
        validate_sql(sql)

    columns, rows = execute_query(sql)
    optimizations = suggest_optimizations(sql)

   # print("\nFinal SQL:\n", sql)
    print("\nResults:")
    for row in rows:
        print(row)

    if optimizations:
        print("\nOptimization Suggestions:")
        for opt in optimizations:
            print("-", opt)

    visualize(columns, rows)
