"""Supabase pgvector interactions for DataSense Agent."""

from __future__ import annotations


def upsert_vectors(vectors: list[list[float]], metadata: list[dict]) -> None:
    """Upsert vectors and metadata into Supabase pgvector."""
    # Sprint 2: TODO implement Supabase pgvector upsert.
    raise NotImplementedError("Sprint 2: vector upsert not implemented yet.")


def similarity_search(query_embedding: list[float], top_k: int = 5) -> list[dict]:
    """Run similarity search against Supabase pgvector index."""
    # Sprint 2: TODO implement similarity search.
    raise NotImplementedError("Sprint 2: similarity search not implemented yet.")
