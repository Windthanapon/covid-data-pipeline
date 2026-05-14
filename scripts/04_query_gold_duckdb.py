import duckdb
from pathlib import Path

GOLD_PATH = Path("/opt/airflow/data/gold/covid_daily_summary.parquet")

def main():
    if not GOLD_PATH.exists():
        raise FileNotFoundError(f"Gold file not found: {GOLD_PATH}")

    con = duckdb.connect()

    query = f"""
    SELECT
        country_region,
        who_region,
        MAX("date") AS latest_date,
        MAX(total_confirmed) AS latest_confirmed,
        MAX(total_deaths) AS latest_deaths,
        ROUND(MAX(death_rate) * 100, 2) AS death_rate_percent
    FROM read_parquet('{GOLD_PATH.as_posix()}')
    GROUP BY
        country_region,
        who_region
    ORDER BY
        latest_confirmed DESC
    LIMIT 10
    """

    result = con.execute(query).fetchdf()

    print("Top 10 Countries by Confirmed Cases")
    print(result)

if __name__ == "__main__":
    main()