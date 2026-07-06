# Processed Data

## Overview

The processed data used in this project is generated through a **Databricks ETL pipeline**, following the Medallion Architecture pattern. Each stage progressively refines the raw data into clean, structured, and analytics-ready tables.

## Processing Stages

| Stage | Description |
|-------|-------------|
| **Bronze Layer** | Raw data ingested as-is from AWS S3, with minimal transformation to preserve source fidelity |
| **Silver Layer** | Cleaned, deduplicated, and standardized data with enforced schema and validated data types |
| **Gold Layer** | Aggregated, business-level tables optimized for reporting and analytics |
| **Analytics Fact Table** | Final consolidated fact table joining customer, card, and transaction dimensions, used directly by Power BI |

## Data Availability

> **Note:** The processed datasets (Bronze, Silver, Gold, and the Analytics Fact Table) are **not included in this repository**, as they are generated dynamically within Databricks as part of the ETL pipeline rather than stored as static files.
>
> To reproduce the processed outputs, run the notebooks in the `notebooks/` directory against the raw dataset within a Databricks environment.

---

*For raw data details, see [`DATASET_INFO.md`](./DATASET_INFO.md).*
