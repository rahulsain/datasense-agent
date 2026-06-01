"""Data ingestion utilities for Retrieval-Augmented Generation."""

from __future__ import annotations


def load_and_chunk_documents(
    file_paths: list[str], chunk_size: int = 1000, overlap: int = 200
) -> list[str]:
    """Load PDF/CSV files and split them into chunks for indexing."""
    # Sprint 2: TODO implement PDF/CSV loading and chunking.
    raise NotImplementedError("Sprint 2: ingestion pipeline not implemented yet.")
