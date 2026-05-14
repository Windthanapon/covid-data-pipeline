import pandas as pd
from pathlib import Path

SILVER_PATH = Path("/opt/airflow/data/silver/covid_clean.parquet")
GOLD_PATH = Path("/opt/airflow/data/gold/covid_daily_summary.parquet")

def main():
    GOLD_PATH.parent.mkdir(parents=True, exist_ok=True)

    df = pd.read_parquet(SILVER_PATH)

    gold = (
        df.groupby(
            ["date", "country_region", "who_region"],
            as_index=False
        )
        .agg(
            total_confirmed=("confirmed", "sum"),
            total_deaths=("deaths", "sum"),
            total_recovered=("recovered", "sum"),
            total_active=("active", "sum")
        )
    )

    gold["death_rate"] = (
        gold["total_deaths"] / gold["total_confirmed"]
    ).fillna(0)

    gold["recovery_rate"] = (
        gold["total_recovered"] / gold["total_confirmed"]
    ).fillna(0)

    gold.to_parquet(
        GOLD_PATH,
        index=False,
        engine="pyarrow"
    )

    print("Gold layer created successfully")
    print(f"Output: {GOLD_PATH}")
    print(f"Rows: {len(gold)}")

if __name__ == "__main__":
    main()