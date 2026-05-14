import pandas as pd
from pathlib import Path

BRONZE_PATH = Path("/opt/airflow/data/bronze/covid_raw.parquet")
SILVER_PATH = Path("/opt/airflow/data/silver/covid_clean.parquet")

def main():
    SILVER_PATH.parent.mkdir(parents=True, exist_ok=True)

    df = pd.read_parquet(BRONZE_PATH)

    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace("/", "_", regex=False)
        .str.replace(" ", "_", regex=False)
    )

    df["date"] = pd.to_datetime(df["date"])

    df["province_state"] = df["province_state"].fillna("N/A")
    df["country_region"] = df["country_region"].str.strip()
    df["who_region"] = df["who_region"].fillna("Unknown").str.strip()

    numeric_cols = ["confirmed", "deaths", "recovered", "active"]

    for col in numeric_cols:
        df[col] = (
            pd.to_numeric(df[col], errors="coerce")
            .fillna(0)
            .astype("int64")
        )

    df["calculated_active"] = (
        df["confirmed"] - df["deaths"] - df["recovered"]
    )

    df["is_active_valid"] = df["active"] == df["calculated_active"]

    df.to_parquet(
        SILVER_PATH,
        index=False,
        engine="pyarrow"
    )

    print("Silver layer created successfully")
    print(f"Output: {SILVER_PATH}")
    print(f"Rows: {len(df)}")
    print(f"Invalid active rows: {(~df['is_active_valid']).sum()}")

if __name__ == "__main__":
    main()