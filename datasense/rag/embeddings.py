"""Embedding generation helpers for DataSense Agent."""

from __future__ import annotations


def build_embeddings(
    text_chunks: list[str], provider: str = "sentence-transformers"
) -> list[list[float]]:
    """Generate embeddings using sentence-transformers or Claude embeddings."""
    # Sprint 2: TODO implement embedding generation.
    raise NotImplementedError("Sprint 2: embeddings pipeline not implemented yet.")
