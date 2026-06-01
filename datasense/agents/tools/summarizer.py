"""Dataset summarization tool interface."""

from __future__ import annotations

TOOL_DESCRIPTION = "Summarize uploaded or queried dataset content with key metrics and insights."


def summarize_dataset(records: list[dict]) -> str:
    """Return a concise summary of a dataset."""
    # Sprint 3: TODO implement dataset summarization.
    raise NotImplementedError("Sprint 3: summarizer tool not implemented yet.")
