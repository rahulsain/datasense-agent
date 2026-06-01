"""Anthropic Claude client wrapper for streaming chat responses."""

from __future__ import annotations

from collections.abc import Iterator

from anthropic import Anthropic

from datasense.config import get_settings


def _build_client() -> Anthropic:
    """Create an Anthropic client using configured credentials."""
    settings = get_settings()
    return Anthropic(api_key=settings.anthropic_api_key)


def stream_chat(messages: list[dict]) -> Iterator[str]:
    """Yield text deltas from Anthropic Messages streaming API."""
    settings = get_settings()
    client = _build_client()

    with client.messages.stream(
        model=settings.anthropic_model,
        max_tokens=settings.anthropic_max_tokens,
        messages=messages,
    ) as stream:
        for text in stream.text_stream:
            yield text
