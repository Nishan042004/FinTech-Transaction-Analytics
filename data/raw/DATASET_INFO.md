# Dataset Information

## Source

**IBM Synthetic Credit Card Transaction Dataset**

A publicly available synthetic dataset designed to simulate realistic financial transaction behavior, including customer demographics, card attributes, and transaction-level detail — commonly used for fraud detection and financial analytics projects.

## Files Used

| File | Description |
|------|-------------|
| `users.csv` | Customer demographic and profile data (age, income, state, FICO score, etc.) |
| `cards.csv` | Card-level attributes (card brand, card type, credit limit, chip-enabled status, etc.) |
| `transactions.csv` | Individual transaction records (amount, merchant, timestamp, fraud label, etc.) |

## Description

This project uses a synthetic financial dataset containing customer, card, and transaction-level information to build an **end-to-end data analytics pipeline**. The pipeline covers the full lifecycle of the data — from raw ingestion to business-ready reporting — using the following stack:

- **AWS S3** — cloud storage and data lake landing zone
- **Databricks (PySpark)** — distributed data processing across Bronze, Silver, and Gold layers
- **Databricks SQL** — query layer for curated, analytics-ready tables
- **Power BI** — final visualization and dashboarding layer

The result is a set of interactive dashboards covering transaction analytics, customer insights, card performance, merchant behavior, and fraud analysis.

## Data Access

> **Note:** The raw datasets are not included in this repository due to file size constraints.
>
> To reproduce this project, please download the dataset from the original source, or substitute an equivalent financial transaction dataset with a comparable schema (users, cards, transactions).

---

*For questions about data structure or pipeline design, refer to [`ARCHITECTURE.md`](./ARCHITECTURE.md).*
