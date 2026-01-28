import re


def extract_sql(text: str) -> str:
    """
    Extract the FIRST valid SELECT statement from LLM output.
    """

    # Remove markdown blocks like ```sql ... ```
    text = re.sub(r"```.*?```", "", text, flags=re.DOTALL)

    # Find SELECT ... ;
    match = re.search(
        r"(SELECT\s+.+?;)",
        text,
        flags=re.IGNORECASE | re.DOTALL
    )

    if not match:
        raise ValueError("No SELECT statement found")

    return match.group(1).strip()


def validate_sql(sql: str) -> None:
    """
    SECURITY ONLY — assumes SQL is already extracted.
    """
    forbidden = re.compile(
        r"\b(DELETE|DROP|UPDATE|INSERT|ALTER|TRUNCATE)\b",
        re.IGNORECASE
    )

    if forbidden.search(sql):
        raise ValueError("Unsafe SQL detected")
