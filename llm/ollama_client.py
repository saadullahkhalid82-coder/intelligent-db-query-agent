import asyncio
import httpx

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "mistral"


async def nl_to_sql(user_query: str, schema: str) -> str:
    prompt = f"""
You are a system that converts English questions into SQLite SQL.

DATABASE SCHEMA:
{schema}

RULES (IMPORTANT):
- Output ONLY ONE SQLite SELECT statement
- Do NOT explain anything
- Do NOT ask questions
- Do NOT use markdown
- The output MUST start with SELECT and end with a semicolon

QUESTION:
{user_query}

SQL:
"""



    timeout = httpx.Timeout(
        connect=30.0,
        read=300.0,
        write=30.0,
        pool=30.0
    )

    for attempt in range(3):
        try:
            async with httpx.AsyncClient(timeout=timeout) as client:
                response = await client.post(
                    OLLAMA_URL,
                    json={
                        "model": MODEL,
                        "prompt": prompt,
                        "stream": False
                    }
                )
                response.raise_for_status()
                return response.json()["response"].strip()

        except httpx.ReadTimeout:
            if attempt == 2:
                raise
            await asyncio.sleep(5)  
