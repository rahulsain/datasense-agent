"""Airflow DAG for daily data-quality checks and alerting."""

from __future__ import annotations

from datetime import datetime

from airflow import DAG
from airflow.operators.python import PythonOperator


def run_quality_checks_task() -> None:
    """Placeholder for data-quality checks."""
    # Sprint 4: TODO implement data-quality checks.


def send_alert_task() -> None:
    """Placeholder for sending quality alerts."""
    # Sprint 4: TODO implement alerting logic.


with DAG(
    dag_id="datasense_daily_quality",
    start_date=datetime(2026, 1, 1),
    schedule="@daily",
    catchup=False,
) as dag:
    run_quality_checks = PythonOperator(
        task_id="run_quality_checks",
        python_callable=run_quality_checks_task,
    )

    send_alert = PythonOperator(
        task_id="send_alert",
        python_callable=send_alert_task,
    )

    run_quality_checks >> send_alert
