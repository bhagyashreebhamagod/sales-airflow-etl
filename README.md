# Sales ETL Pipeline with Apache Airflow

A batch ETL pipeline that extracts raw sales data, cleans and transforms it,
and loads it into a SQLite data warehouse — orchestrated end-to-end with
Apache Airflow.

## Why this project
Builds on an earlier pandas/SQL-only ETL script by adding proper **orchestration**:
scheduling, task dependencies, automatic retries, and observability — the
pieces that separate a one-off script from a production-style data pipeline.

## Pipeline (DAG: `sales_etl_pipeline`)

```
extract_sales_data  >>  transform_sales_data  >>  load_sales_warehouse
```

| Task | What it does |
|---|---|
| `extract_sales_data` | Reads raw sales CSV |
| `transform_sales_data` | Fills missing quantities, fixes types, dedupes, computes `line_total` |
| `load_sales_warehouse` | Loads clean data into SQLite (`sales_fact` table) and builds a `revenue_by_category` summary table |

- **Schedule:** runs daily (`@daily`)
- **Retries:** 2 retries with a 5-minute delay on task failure
- **Tags:** `etl`, `sales`, `data-engineering`

## Tech Stack
- Apache Airflow (PythonOperator, DAG scheduling, retries)
- Python, Pandas
- SQLite
- Docker Compose (local Airflow environment)

## Project Structure
```
sales-airflow-etl/
├── dags/
│   └── sales_etl_dag.py
├── scripts/
│   ├── extract.py
│   ├── transform.py
│   └── load.py
├── data/
│   └── raw_sales.csv
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## Run Locally

```bash
docker compose up
```

Airflow UI: http://localhost:8080 (default user: `admin`)
Trigger the `sales_etl_pipeline` DAG from the UI or CLI:

```bash
docker compose exec airflow-webserver airflow dags trigger sales_etl_pipeline
```

## Output
- `data/sales_warehouse.db` — SQLite warehouse with:
  - `sales_fact` — cleaned, row-level sales data
  - `revenue_by_category` — aggregated revenue per product category

## Learning Outcomes
- Airflow DAG design (tasks, dependencies, scheduling, retries)
- Batch ETL pipeline orchestration
- Data cleaning and transformation with Pandas
- Data warehousing and reporting with SQLite
