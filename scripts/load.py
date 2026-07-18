"""
Load task: loads the cleaned data into a SQLite warehouse and builds a
simple revenue-by-category summary table for reporting.
"""
import sqlite3
import pandas as pd

TRANSFORMED_PATH = "/opt/airflow/data/_transformed.csv"
DB_PATH = "/opt/airflow/data/sales_warehouse.db"


def load():
    df = pd.read_csv(TRANSFORMED_PATH)

    conn = sqlite3.connect(DB_PATH)
    df.to_sql("sales_fact", conn, if_exists="replace", index=False)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS revenue_by_category AS
        SELECT category, SUM(line_total) AS total_revenue
        FROM sales_fact
        GROUP BY category
    """)
    conn.execute("DELETE FROM revenue_by_category")
    conn.execute("""
        INSERT INTO revenue_by_category
        SELECT category, SUM(line_total) AS total_revenue
        FROM sales_fact
        GROUP BY category
    """)
    conn.commit()

    summary = pd.read_sql("SELECT * FROM revenue_by_category", conn)
    print(f"[load] Loaded {len(df)} rows into sales_fact")
    print(summary)

    conn.close()


if __name__ == "__main__":
    load()
