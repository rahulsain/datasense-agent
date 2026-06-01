# Architecture

```mermaid
flowchart LR
    UI["Streamlit UI"] --> AGENT["LangChain/LangGraph Agent"]
    AGENT --> CLAUDE["Anthropic Claude API"]
    AGENT --> SUPABASE["Supabase + pgvector"]
    AGENT --> AIRFLOW["Airflow DAG (alerts)"]
    AIRFLOW --> ALERTS["Email/Slack alerts"]
    CI["GitHub Actions CI"] --> UI
```

DataSense Agent uses a Streamlit front-end to collect user prompts, a LangChain/LangGraph
orchestrator for tool usage, Anthropic Claude for reasoning, Supabase pgvector for retrieval,
and Airflow for scheduled data-quality checks with alerting.
