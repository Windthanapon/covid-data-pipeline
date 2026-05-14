# COVID-19 Local Data Pipeline

## Project Overview

โปรเจกต์นี้เป็นการสร้างระบบ Data Pipeline แบบ Local สำหรับประมวลผลข้อมูล COVID-19 โดยใช้ Apache Airflow, Docker, Python, Parquet และ DuckDB

วัตถุประสงค์ของโปรเจกต์คือการแสดงแนวคิดด้าน Data Engineering ตั้งแต่การนำเข้าข้อมูลดิบ (Raw CSV) การแปลงข้อมูล การตรวจสอบคุณภาพข้อมูล การจัดเก็บข้อมูลแบบ Layered Architecture (Bronze / Silver / Gold) ไปจนถึงการสร้าง Profiling Report สำหรับตรวจสอบผลลัพธ์หลัง Pipeline ทำงานเสร็จ

---

# Architecture

โปรเจกต์นี้ใช้แนวคิดแบบ Bronze / Silver / Gold Architecture

```text
                +-------------------+
                |   Raw CSV File    |
                +-------------------+
                           |
                           v
                +-------------------+
                |   Bronze Layer    |
                |  Raw Parquet File |
                +-------------------+
                           |
                           v
                +-------------------+
                |   Silver Layer    |
                | Cleaned Parquet   |
                +-------------------+
                           |
                           v
                +-------------------+
                |    Gold Layer     |
                | Aggregated Data   |
                +-------------------+
                           |
                           v
                +-------------------+
                | DuckDB Query      |
                +-------------------+
                           |
                           v
                +-------------------+
                | Profiling Report  |
                +-------------------+
```

---

# Project Structure

```text
covid-data-pipeline/
│
├── dags/
│   ├── __pycache__/
│   └── covid_pipeline_dag.py
│
├── data/
│   ├── bronze/
│   ├── gold/
│   ├── raw/
│   └── silver/
│
├── logs/
│
├── reports/
│   └── gold_data_report.md
│
├── scripts/
│   ├── 01_ingest_raw_to_bronze.py
│   ├── 02_clean_bronze_to_silver.py
│   ├── 03_aggregate_silver_to_gold.py
│   ├── 04_query_gold_duckdb.py
│   └── 05_data_profiling_report.py
│
├── airflow_dag_graph.png
├── docker-compose.yml
├── README.md
└── requirements.txt
```

---

# Folder Description

| Folder / File | Description |
|---|---|
| dags/ | เก็บไฟล์ Airflow DAG |
| scripts/ | เก็บ Python Scripts สำหรับ Pipeline |
| data/raw/ | เก็บไฟล์ CSV ต้นฉบับ |
| data/bronze/ | เก็บ Bronze Parquet |
| data/silver/ | เก็บ Silver Parquet ที่ผ่านการ Clean |
| data/gold/ | เก็บ Gold Parquet ที่ Aggregate แล้ว |
| reports/ | เก็บ Profiling Report |
| logs/ | เก็บ Airflow Logs |
| docker-compose.yml | ไฟล์ Docker Compose |
| requirements.txt | รายชื่อ Python Packages |
| README.md | เอกสารโปรเจกต์ |
| airflow_dag_graph.png | Screenshot Airflow DAG |

---

# Tools and Technologies

| Tool | Purpose |
|---|---|
| VS Code | ใช้พัฒนาโปรเจกต์ |
| Docker | รัน Environment |
| Docker Compose | จัดการ Service |
| Apache Airflow | ควบคุม Workflow |
| Python | ภาษาในการประมวลผลข้อมูล |
| Pandas | ใช้ Transform ข้อมูล |
| PyArrow | ใช้จัดการ Parquet |
| DuckDB | ใช้ Query Parquet |
| Markdown | ใช้สร้าง Report |

---

# Quick Start

## 1. Clone หรือ Download โปรเจกต์

```bash
git clone <repository-url>
cd covid-data-pipeline
```

หรือ Download ZIP แล้วเปิด Project ด้วย VS Code

---

## 2. Start Docker และ Airflow

```bash
docker compose up
```

หรือรันแบบ background:

```bash
docker compose up -d
```

---

## 3. เปิด Airflow UI

เปิด Browser ไปที่:

```text
http://localhost:8080
```

Login:

```text
Username: admin
Password: admin
```

---

## 4. Trigger Pipeline

ใน Airflow:

```text
DAGs
→ covid_local_lakehouse_pipeline
→ Trigger DAG
```

---

# Running the Pipeline

Airflow DAG จะทำงานตามลำดับดังนี้:

```text
start
   ↓
ingest_raw_to_bronze
   ↓
transform_bronze_to_silver
   ↓
aggregate_silver_to_gold
   ↓
query_gold_duckdb
   ↓
profile_gold_data
   ↓
end
```

---

# Pipeline Step Details

## 1. Ingest Raw to Bronze

Script:

```text
scripts/01_ingest_raw_to_bronze.py
```

หน้าที่:

- อ่านไฟล์ CSV
- แปลง CSV เป็น Parquet
- เก็บลง Bronze Layer

Output:

```text
data/bronze/covid_raw.parquet
```

---

## 2. Transform Bronze to Silver

Script:

```text
scripts/02_clean_bronze_to_silver.py
```

หน้าที่:

- Clean column names
- Convert date type
- Handle missing values
- Convert numeric type
- Validate data

Output:

```text
data/silver/covid_clean.parquet
```

---

## 3. Aggregate Silver to Gold

Script:

```text
scripts/03_aggregate_silver_to_gold.py
```

หน้าที่:

- Aggregate ข้อมูลตาม:
  - วันที่
  - ประเทศ
  - WHO Region

คำนวณ:

- total confirmed
- total deaths
- total recovered
- total active
- death rate
- recovery rate

Output:

```text
data/gold/covid_daily_summary.parquet
```

---

## 4. Query Gold Data

Script:

```text
scripts/04_query_gold_duckdb.py
```

หน้าที่:

- Query Gold Layer ด้วย DuckDB
- แสดงประเทศที่มีจำนวนผู้ติดเชื้อสูงสุด

---

## 5. Generate Profiling Report

Script:

```text
scripts/05_data_profiling_report.py
```

หน้าที่:

- สร้าง Markdown Report
- ตรวจสอบ:
  - row count
  - column count
  - missing values
  - date range
  - top countries
  - sample data

Output:

```text
reports/gold_data_report.md
```

---

# Detection Methodology

โปรเจกต์นี้มีการตรวจสอบคุณภาพข้อมูลในหลายขั้นตอน

---

## 1. Data Cleaning

Silver Layer ทำการ:

- Standardize columns
- Handle null values
- Convert data types
- Clean string values

ตัวอย่าง:

```python
df.columns = (
    df.columns
    .str.strip()
    .str.lower()
)
```

---

## 2. Missing Value Detection

ตรวจสอบ Missing Values:

```python
df.isnull().sum()
```

เพื่อให้มั่นใจว่า Gold Layer ไม่มีข้อมูลหาย

---

## 3. Data Validation

ตรวจสอบ Active Cases:

```python
calculated_active =
confirmed - deaths - recovered
```

Validation:

```python
is_active_valid
```

---

## 4. Aggregation Validation

Gold Layer ตรวจสอบ:

- aggregation correctness
- country totals
- WHO region grouping
- analytical metrics

---

## 5. Profiling Report Validation

Profiling Report ตรวจสอบ:

- row count
- column count
- missing values
- date range
- sample data
- top country statistics

---

# Expected Output

หลัง Pipeline ทำงานสำเร็จ จะได้ไฟล์:

```text
data/bronze/covid_raw.parquet
data/silver/covid_clean.parquet
data/gold/covid_daily_summary.parquet
reports/gold_data_report.md
```

---

# Airflow DAG

ชื่อ DAG:

```text
covid_local_lakehouse_pipeline
```

---

# Key Features

- Local Data Pipeline
- Airflow Workflow Orchestration
- Dockerized Environment
- Bronze / Silver / Gold Architecture
- ETL Processing
- Data Validation
- Data Profiling
- DuckDB SQL Query Layer
- Parquet Optimization

---

# Conclusion

โปรเจกต์นี้แสดงการสร้างระบบ Data Pipeline แบบ Local โดยใช้ Apache Airflow, Docker, Python, Parquet และ DuckDB

Pipeline นี้สามารถ:

- อ่านข้อมูล CSV
- แปลงเป็น Parquet
- Clean และ Validate ข้อมูล
- Aggregate ข้อมูล
- Query ข้อมูลด้วย DuckDB
- Generate Profiling Report