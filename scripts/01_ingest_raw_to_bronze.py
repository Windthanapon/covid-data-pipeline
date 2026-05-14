import pandas as pd
from pathlib import Path

RAW_PATH = Path("/opt/airflow/data/raw/covid_19_clean_complete.csv")
BRONZE_PATH = Path("/opt/airflow/data/bronze/covid_raw.parquet")

def main():
    BRONZE_PATH.parent.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(RAW_PATH)

    df.to_parquet(
        BRONZE_PATH,
        index=False,
        engine="pyarrow"
    )

    print("Bronze layer created successfully")
    print(f"Output: {BRONZE_PATH}")
    print(f"Rows: {len(df)}")
    print(f"Columns: {list(df.columns)}")

if __name__ == "__main__":
    main()