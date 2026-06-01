"""Natural-language to SQL execution tool interface."""

from __future__ import annotations

TOOL_DESCRIPTION = (
    "Translate natural-language analytics questions into SQL and return query results."
)


def run_sql_tool(question: str, table_schemas: dict[str, list[str]]) -> dict:
    """Convert NL question to SQL, execute it, and return structured results."""
    # Sprint 3: TODO implement NL->SQL->result flow.
    raise NotImplementedError("Sprint 3: SQL tool not implemented yet.")
