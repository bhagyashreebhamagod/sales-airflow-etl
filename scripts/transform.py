"""
Transform task: cleans nulls, fixes types, and computes derived columns
(line_total) used by downstream reporting.
"""
import pandas as pd

EXTRACTED_PATH = "/opt/airflow/data/_extracted.csv"
TRANSFORMED_PATH = "/opt/airflow/data/_transformed.csv"


def transform():
    df = pd.read_csv(EXTRACTED_PATH)

    before = len(df)
    df["quantity"] = df["quantity"].fillna(1).astype(int)
    df["order_date"] = pd.to_datetime(df["order_date"])
    df["line_total"] = df["quantity"] * df["unit_price"]
    df = df.drop_duplicates(subset=["order_id"])

    print(f"[transform] {before} -> {len(df)} rows after cleaning")
    df.to_csv(TRANSFORMED_PATH, index=False)
    return TRANSFORMED_PATH


if __name__ == "__main__":
    transform()
