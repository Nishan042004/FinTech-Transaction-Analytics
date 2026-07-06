# Solution Architecture

## Project

FinTech Transaction Analytics Platform

## Technology Stack

- AWS S3
- Python (Pandas)
- Databricks
- PySpark
- Delta Lake
- Databricks SQL
- Power BI

---

## Data Flow

IBM Synthetic Credit Card Dataset

↓

AWS S3 (Raw Data Lake)

↓

Python Data Quality Assessment

↓

Databricks (PySpark ETL)

↓

Bronze Layer

↓

Silver Layer

↓

Gold Layer

↓

Analytics Fact Table

↓

Databricks SQL

↓

Power BI Dashboard

---

## Output

- Executive Overview Dashboard
- Customer Insights Dashboard
- Card Performance Dashboard
- Merchant & Transaction Analysis Dashboard
- Fraud Analysis Dashboard

---

## Architecture Pattern

This project follows the Medallion Architecture (Bronze → Silver → Gold) to transform raw transactional data into an analytics-ready dataset for business reporting and visualization.