"""Smoke tests for package import and configuration loading."""

from __future__ import annotations

from datasense.config import get_settings


def test_get_settings_loads(monkeypatch) -> None:
    """Settings should load when required API key is provided."""
    get_settings.cache_clear()
    monkeypatch.setenv("ANTHROPIC_API_KEY", "test-key")

    settings = get_settings()

    assert settings.anthropic_api_key == "test-key"
    assert settings.anthropic_model == "claude-haiku-4-5-20251001"


def test_datasense_imports_cleanly(monkeypatch) -> None:
    """The package and Sprint stubs should import without side effects."""
    get_settings.cache_clear()
    monkeypatch.setenv("ANTHROPIC_API_KEY", "test-key")

    import datasense  # noqa: F401
    import datasense.agents.agent  # noqa: F401
    import datasense.db.supabase_client  # noqa: F401
    import datasense.rag.embeddings  # noqa: F401
    import datasense.rag.ingestion  # noqa: F401
    import datasense.rag.vectorstore  # noqa: F401
