# Airflow (isolated environment)

Airflow dependencies are intentionally separated from the app dependencies because of
tighter pinning requirements.

## Local setup

```bash
python -m venv .venv-airflow
source .venv-airflow/bin/activate
pip install --upgrade pip
pip install "apache-airflow==2.10.3" --constraint "https://raw.githubusercontent.com/apache/airflow/constraints-2.10.3/constraints-3.11.txt"
export AIRFLOW_HOME=$(pwd)/airflow/.airflow
airflow db init
airflow webserver --port 8080
# In another terminal
airflow scheduler
```

Place DAGs in `airflow/dags/`.
