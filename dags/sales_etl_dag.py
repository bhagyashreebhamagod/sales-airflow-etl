"""
Sales ETL DAG
-------------
Orchestrates a daily Extract -> Transform -> Load pipeline for sales data
using Apache Airflow. Demonstrates task dependencies, retries, and
scheduling for a batch data pipeline running into a SQLite warehouse.
"""
from datetime import datetime, timedelta

from airflow import DAG
from airflow.operators.python import PythonOperator

import sys
sys.path.append("/opt/airflow/scripts")

from extract import extract
from transform import transform
from load import load

default_args = {
    "owner": "bhagyashree",
    "retries": 2,
    "retry_delay": timedelta(minutes=5),
}

with DAG(
    dag_id="sales_etl_pipeline",
    description="Daily ETL pipeline: extract sales CSV, clean/transform, load into SQLite warehouse",
    default_args=default_args,
    schedule_interval="@daily",
    start_date=datetime(2026, 6, 1),
    catchup=False,
    tags=["etl", "sales", "data-engineering"],
) as dag:

    extract_task = PythonOperator(
        task_id="extract_sales_data",
        python_callable=extract,
    )

    transform_task = PythonOperator(
        task_id="transform_sales_data",
        python_callable=transform,
    )

    load_task = PythonOperator(
        task_id="load_sales_warehouse",
        python_callable=load,
    )

    extract_task >> transform_task >> load_task
