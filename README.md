# DataSense Agent

An agentic AI assistant for data analysis and alerting, built for fast insight-to-action loops.

![CI](https://github.com/rahulsain/datasense-agent/actions/workflows/ci.yml/badge.svg)
![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)
![Python 3.11](https://img.shields.io/badge/Python-3.11-blue.svg)

## Architecture

```mermaid
flowchart LR
    UI["Streamlit UI"] --> AGENT["LangChain/LangGraph Agent"]
    AGENT --> CLAUDE["Anthropic Claude API"]
    AGENT --> SUPABASE["Supabase + pgvector"]
    AGENT --> AIRFLOW["Airflow DAG (alerts)"]
    AIRFLOW --> ALERTS["Email/Slack alerts"]
    CI["GitHub Actions CI"] --> UI
```

## Features

- Streaming chat UX powered by the Anthropic Messages API.
- Typed environment configuration with sane defaults for quick local setup.
- Forward-compatible module scaffolding for RAG, tools, orchestration, and alerting.
- CI pipeline with Ruff + Pytest.
- Airflow isolated into a separate dependency set to avoid app dependency conflicts.

## Quickstart

```bash
git clone https://github.com/rahulsain/datasense-agent.git
cd datasense-agent
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
streamlit run streamlit_app.py
```

> Default model is `claude-haiku-4-5-20251001` for low-cost demos.
> Swap to `claude-sonnet-4-6` in `.env` for higher-quality responses.

## Environment Variables

| Variable | Required | Default | Description |
| --- | --- | --- | --- |
| `ANTHROPIC_API_KEY` | Yes | — | Anthropic API key for Claude requests. |
| `ANTHROPIC_MODEL` | No | `claude-haiku-4-5-20251001` | Claude model identifier. |
| `ANTHROPIC_MAX_TOKENS` | No | `1024` | Max output tokens per response. |
| `SUPABASE_URL` | No | — | Supabase project URL for vector storage. |
| `SUPABASE_KEY` | No | — | Supabase API key. |
| `ALERT_EMAIL` | No | — | Email recipient for quality alerts. |
| `SLACK_WEBHOOK_URL` | No | — | Slack webhook for alert notifications. |

## Roadmap (6 Sprints)

- [x] Sprint 1: Working Streamlit + Claude streaming chat foundation.
- [ ] Sprint 2: RAG ingestion, embeddings, and pgvector retrieval.
- [ ] Sprint 3: LangGraph agent and data-analysis tools.
- [ ] Sprint 4: Airflow daily data-quality DAG + alerting hooks.
- [ ] Sprint 5: Architecture and deployment hardening docs.
- [ ] Sprint 6: Production persistence, auth, observability, and guardrails.

## Directory Tree

```text
datasense-agent/
  .github/workflows/ci.yml
  airflow/
    dags/data_quality_dag.py
    requirements.txt
    README.md
  data/samples/.gitkeep
  docs/architecture.md
  datasense/
    __init__.py
    config.py
    llm.py
    rag/__init__.py
    rag/ingestion.py
    rag/embeddings.py
    rag/vectorstore.py
    agents/__init__.py
    agents/agent.py
    agents/tools/__init__.py
    agents/tools/sql_tool.py
    agents/tools/summarizer.py
    agents/tools/anomaly_detector.py
    db/__init__.py
    db/supabase_client.py
    ui/__init__.py
    ui/chat.py
  tests/__init__.py
  tests/test_smoke.py
  streamlit_app.py
  .env.example
  .gitignore
  .pre-commit-config.yaml
  LICENSE
  pyproject.toml
  requirements.txt
  README.md
```

## License

MIT © 2026 Rahul Sain
