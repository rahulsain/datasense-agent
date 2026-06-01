# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

```bash
# Install dependencies (uses uv with Python 3.12 — system default is 3.14 which lacks wheels for some deps)
uv venv --python 3.12 .venv
.venv\Scripts\activate    # Windows
uv pip install -r requirements.txt

# Run the app
streamlit run streamlit_app.py

# Lint (line-length 100, target py311)
ruff check .

# Format
ruff format .

# Run all tests
pytest -q

# Run a single test
pytest tests/test_smoke.py::test_name -q

# Pre-commit hooks (lint + format on staged files)
pre-commit run --all-files
```

### Airflow (isolated environment)

Airflow must run in a **separate venv** due to dependency conflicts. Uses Python 3.12 (Airflow 3.x has no Python 3.14 constraints). **Airflow only executes on POSIX systems — on Windows use WSL2 for `airflow webserver`/`scheduler`; the venv below is for editing/import purposes.**

```bash
# Create venv using uv's Python 3.12 (py launcher doesn't see it on this machine)
"C:\Users\rahul.sain\AppData\Roaming\uv\python\cpython-3.12.3-windows-x86_64-none\python.exe" -m venv airflow/.venv-airflow
airflow\.venv-airflow\Scripts\activate
pip install "apache-airflow==3.2.2" \
  --constraint "https://raw.githubusercontent.com/apache/airflow/constraints-3.2.2/constraints-3.12.txt"
# Execution (requires WSL2 on Windows):
airflow db migrate
airflow webserver
airflow scheduler
```

## Architecture

DataSense Agent is a 6-sprint agentic AI data-analysis platform. **Sprint 1 is complete** (streaming chat UI + LLM integration). Sprints 2–6 are scaffolded with `TODO` stubs.

### Layers and data flow

```
streamlit_app.py
  └─ datasense/ui/chat.py        ← Streamlit chat UI (session state, streaming)
        └─ datasense/llm.py      ← Anthropic Claude streaming client
              └─ datasense/config.py  ← Pydantic settings from .env

(Sprint 3) datasense/agents/agent.py   ← LangGraph orchestrator
  ├─ agents/tools/sql_tool.py          ← NL-to-SQL execution
  ├─ agents/tools/summarizer.py        ← Dataset metrics & summary
  └─ agents/tools/anomaly_detector.py  ← Z-score anomaly detection

(Sprint 2) datasense/rag/
  ├─ ingestion.py      ← PDF/CSV chunking
  ├─ embeddings.py     ← sentence-transformers or Claude embeddings
  └─ vectorstore.py    ← Supabase pgvector upsert & similarity search

(Sprint 6) datasense/db/supabase_client.py  ← Supabase client factory

(Sprint 4) airflow/dags/data_quality_dag.py ← Daily data-quality checks + alerts
```

### Key design decisions

- **Config**: `datasense/config.py` uses `pydantic-settings` with `@lru_cache`. All env vars flow through `get_settings()`. Required: `ANTHROPIC_API_KEY`. Optional: `SUPABASE_URL`, `SUPABASE_KEY`, `ALERT_EMAIL`, `SLACK_WEBHOOK_URL`.
- **Model default**: `claude-haiku-4-5-20251001` with 1024 max tokens (overridable via env).
- **LLM streaming**: `datasense/llm.py` uses `client.messages.stream()`. The Streamlit UI consumes the stream via `st.write_stream()`.
- **Airflow isolation**: Airflow has its own `airflow/requirements.txt` and must be installed in a separate venv — it conflicts with the main `requirements.txt`.
- **Ruff**: Line length 100, target Python 3.11. Pre-commit and CI both enforce this.

## Environment setup

Copy `.env.example` to `.env` and fill in values:

```
ANTHROPIC_API_KEY=sk-ant-...         # required
ANTHROPIC_MODEL=claude-haiku-4-5-20251001
ANTHROPIC_MAX_TOKENS=1024
SUPABASE_URL=                        # Sprint 2+
SUPABASE_KEY=                        # Sprint 2+
ALERT_EMAIL=                         # Sprint 4
SLACK_WEBHOOK_URL=                   # Sprint 4
```

## CI

GitHub Actions (`.github/workflows/ci.yml`) runs on every push/PR to `main`:
1. `ruff check .` — lint
2. `pytest -q` — smoke tests (monkeypatches `ANTHROPIC_API_KEY`)
