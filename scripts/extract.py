"""
Extract task: reads the raw sales CSV and hands it off to the next task.
In a real pipeline this could be replaced with a DB query, API call, or S3 read.
"""
import pandas as pd

RAW_PATH = "/opt/airflow/data/raw_sales.csv"
EXTRACTED_PATH = "/opt/airflow/data/_extracted.csv"


def extract():
    df = pd.read_csv(RAW_PATH)
    print(f"[extract] Read {len(df)} rows from {RAW_PATH}")
    df.to_csv(EXTRACTED_PATH, index=False)
    return EXTRACTED_PATH


if __name__ == "__main__":
    extract()
