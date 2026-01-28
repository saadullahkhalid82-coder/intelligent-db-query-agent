import asyncio
from database.db_setup import create_database
from agent import intelligent_query_agent


async def main():
    create_database()
    await intelligent_query_agent(
        "Show average salary per department for departments with more than 5 employees"
    )


if __name__ == "__main__":
    asyncio.run(main())

