import pandas as pd
from pathlib import Path

GOLD_PATH = Path("/opt/airflow/data/gold/covid_daily_summary.parquet")
REPORT_PATH = Path("/opt/airflow/reports/gold_data_report.md")

def main():
    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)

    df = pd.read_parquet(GOLD_PATH)

    row_count = len(df)
    column_count = len(df.columns)
    columns = list(df.columns)
    min_date = df["date"].min()
    max_date = df["date"].max()

    missing_values = df.isnull().sum()

    top_countries = (
        df.groupby("country_region", as_index=False)
        .agg(
            max_confirmed=("total_confirmed", "max"),
            max_deaths=("total_deaths", "max")
        )
        .sort_values("max_confirmed", ascending=False)
        .head(10)
    )

    report = f"""
# Gold Data Profiling Report

## Dataset Overview

| Metric | Value |
|---|---:|
| Row Count | {row_count} |
| Column Count | {column_count} |
| Min Date | {min_date} |
| Max Date | {max_date} |

## Columns

{columns}

## Missing Values

{missing_values.to_markdown()}

## Top 10 Countries by Confirmed Cases

{top_countries.to_markdown(index=False)}

## Sample Data

{df.head(10).to_markdown(index=False)}

## Pipeline Summary

This report validates the Gold layer output after the COVID-19 data pipeline has completed.

The pipeline performed the following steps:

1. Loaded raw CSV data.
2. Converted raw CSV to Bronze Parquet.
3. Cleaned and validated data in Silver layer.
4. Aggregated data by date, country, and WHO region.
5. Generated this profiling report from the Gold layer.
"""

    REPORT_PATH.write_text(report, encoding="utf-8")

    print("Gold data profiling report created successfully")
    print(f"Output: {REPORT_PATH}")

if __name__ == "__main__":
    main()