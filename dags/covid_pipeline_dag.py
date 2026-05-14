from datetime import datetime, timedelta

from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.operators.empty import EmptyOperator

default_args = {
    "owner": "data-engineering",
    "retries": 1,
    "retry_delay": timedelta(minutes=1),
}

with DAG(
    dag_id="covid_local_lakehouse_pipeline",
    default_args=default_args,
    description="COVID-19 CSV to Bronze, Silver, Gold Parquet Pipeline",
    start_date=datetime(2024, 1, 1),
    schedule=None,
    catchup=False,
    tags=["covid", "airflow", "docker", "parquet"],
) as dag:

    start = EmptyOperator(task_id="start")

    ingest_raw_to_bronze = BashOperator(
        task_id="ingest_raw_to_bronze",
        bash_command="python /opt/airflow/scripts/01_ingest_raw_to_bronze.py",
    )

    transform_bronze_to_silver = BashOperator(
        task_id="transform_bronze_to_silver",
        bash_command="python /opt/airflow/scripts/02_clean_bronze_to_silver.py",
    )

    aggregate_silver_to_gold = BashOperator(
        task_id="aggregate_silver_to_gold",
        bash_command="python /opt/airflow/scripts/03_aggregate_silver_to_gold.py",
    )

    query_gold_duckdb = BashOperator(
        task_id="query_gold_duckdb",
        bash_command="python /opt/airflow/scripts/04_query_gold_duckdb.py",
    )

    profile_gold_data = BashOperator(
        task_id="profile_gold_data",
        bash_command="python /opt/airflow/scripts/05_data_profiling_report.py",
    )

    end = EmptyOperator(task_id="end")

    (
        start
        >> ingest_raw_to_bronze
        >> transform_bronze_to_silver
        >> aggregate_silver_to_gold
        >> query_gold_duckdb
        >> profile_gold_data
        >> end
    )