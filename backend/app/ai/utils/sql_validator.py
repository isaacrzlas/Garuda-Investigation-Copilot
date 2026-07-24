import re


FORBIDDEN_SQL_KEYWORDS = {
    "INSERT",
    "UPDATE",
    "DELETE",
    "DROP",
    "ALTER",
    "TRUNCATE",
    "EXECUTE",
    "MERGE",
    "CALL",
    "CREATE",
    "GRANT",
    "REVOKE",
}


def validate_read_only_sql(sql: str) -> tuple[bool, str]:
    normalized = sql.strip()
    if not normalized:
        return False, "SQL statement is empty."
    if ";" in normalized:
        return False, "Multiple statements and semicolon chaining are not allowed."
    if "--" in normalized or "/*" in normalized or "*/" in normalized:
        return False, "SQL comments are not allowed."
    if not re.match(r"^(SELECT|WITH)\b", normalized, flags=re.IGNORECASE):
        return False, "Only SELECT or WITH read-only statements are allowed."

    tokens = {token.upper() for token in re.findall(r"[A-Za-z_]+", normalized)}
    blocked = tokens.intersection(FORBIDDEN_SQL_KEYWORDS)
    if blocked:
        return False, f"Unsafe SQL keyword detected: {', '.join(sorted(blocked))}."
    return True, "SQL statement is read-only."

