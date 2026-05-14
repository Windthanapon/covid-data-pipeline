
# Gold Data Profiling Report

## Dataset Overview

| Metric | Value |
|---|---:|
| Row Count | 35156 |
| Column Count | 9 |
| Min Date | 2020-01-22 00:00:00 |
| Max Date | 2020-07-27 00:00:00 |

## Columns

['date', 'country_region', 'who_region', 'total_confirmed', 'total_deaths', 'total_recovered', 'total_active', 'death_rate', 'recovery_rate']

## Missing Values

|                 |   0 |
|:----------------|----:|
| date            |   0 |
| country_region  |   0 |
| who_region      |   0 |
| total_confirmed |   0 |
| total_deaths    |   0 |
| total_recovered |   0 |
| total_active    |   0 |
| death_rate      |   0 |
| recovery_rate   |   0 |

## Top 10 Countries by Confirmed Cases

| country_region   |   max_confirmed |   max_deaths |
|:-----------------|----------------:|-------------:|
| US               |         4290259 |       148011 |
| Brazil           |         2442375 |        87618 |
| India            |         1480073 |        33408 |
| Russia           |          816680 |        13334 |
| South Africa     |          452529 |         7067 |
| Mexico           |          395489 |        44022 |
| Peru             |          389717 |        18418 |
| Chile            |          347923 |         9187 |
| United Kingdom   |          301708 |        45844 |
| Iran             |          293606 |        15912 |

## Sample Data

| date                | country_region      | who_region            |   total_confirmed |   total_deaths |   total_recovered |   total_active |   death_rate |   recovery_rate |
|:--------------------|:--------------------|:----------------------|------------------:|---------------:|------------------:|---------------:|-------------:|----------------:|
| 2020-01-22 00:00:00 | Afghanistan         | Eastern Mediterranean |                 0 |              0 |                 0 |              0 |            0 |               0 |
| 2020-01-22 00:00:00 | Albania             | Europe                |                 0 |              0 |                 0 |              0 |            0 |               0 |
| 2020-01-22 00:00:00 | Algeria             | Africa                |                 0 |              0 |                 0 |              0 |            0 |               0 |
| 2020-01-22 00:00:00 | Andorra             | Europe                |                 0 |              0 |                 0 |              0 |            0 |               0 |
| 2020-01-22 00:00:00 | Angola              | Africa                |                 0 |              0 |                 0 |              0 |            0 |               0 |
| 2020-01-22 00:00:00 | Antigua and Barbuda | Americas              |                 0 |              0 |                 0 |              0 |            0 |               0 |
| 2020-01-22 00:00:00 | Argentina           | Americas              |                 0 |              0 |                 0 |              0 |            0 |               0 |
| 2020-01-22 00:00:00 | Armenia             | Europe                |                 0 |              0 |                 0 |              0 |            0 |               0 |
| 2020-01-22 00:00:00 | Australia           | Western Pacific       |                 0 |              0 |                 0 |              0 |            0 |               0 |
| 2020-01-22 00:00:00 | Austria             | Europe                |                 0 |              0 |                 0 |              0 |            0 |               0 |

## Pipeline Summary

This report validates the Gold layer output after the COVID-19 data pipeline has completed.

The pipeline performed the following steps:

1. Loaded raw CSV data.
2. Converted raw CSV to Bronze Parquet.
3. Cleaned and validated data in Silver layer.
4. Aggregated data by date, country, and WHO region.
5. Generated this profiling report from the Gold layer.
