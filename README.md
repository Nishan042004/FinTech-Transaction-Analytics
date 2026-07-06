# 🚀 FinTech Transaction Analytics Platform

> **An End-to-End FinTech Analytics Platform built on 24+ Million financial transaction records using AWS S3, Python, Databricks, PySpark, Delta Lake, Databricks SQL, and Power BI.**

This project demonstrates how raw financial transaction data can be transformed into an analytics-ready platform capable of delivering actionable business insights through modern data engineering and business intelligence practices.

---

## 📊 Project Highlights

- 📈 Processed **24+ Million** financial transaction records
- ☁️ Built an end-to-end cloud analytics pipeline
- 🏗️ Implemented Medallion Architecture (Bronze → Silver → Gold)
- 🧹 Performed Data Quality Assessment using Python (Pandas)
- ⚡ Built an Analytics Fact Table for reporting
- 📊 Developed 5 interactive Power BI dashboards
- 💡 Performed business analysis using Databricks SQL
- 📂 Followed industry-standard project structure and documentation

---

# 📌 Project Overview

Financial institutions generate millions of transactions every day, making it difficult to identify customer behavior, spending trends, merchant performance, and fraudulent activities using raw transactional data.

This project transforms raw financial datasets into an analytics-ready platform by implementing an end-to-end data pipeline using modern analytics technologies.

The project follows the **Medallion Architecture (Bronze → Silver → Gold)** where raw data is progressively refined into analytics-ready datasets. Python is used for Data Quality Assessment before ETL processing in Databricks, followed by SQL-based business analysis and interactive Power BI dashboards.

### 🎯 Project Objectives

- Build a scalable analytics pipeline
- Perform Data Quality Assessment
- Design Medallion Architecture
- Develop an Analytics Fact Table
- Perform SQL-based business analysis
- Build interactive Power BI dashboards

---

# 🛠️ Technology Stack

| Category | Technologies |
|----------|--------------|
| Programming | Python, SQL |
| Data Processing | PySpark, Pandas |
| Cloud Storage | AWS S3 |
| Analytics Platform | Databricks |
| Data Architecture | Delta Lake, Medallion Architecture |
| Query Engine | Databricks SQL |
| Visualization | Power BI |
| Version Control | Git & GitHub |

---

# 📊 Dataset Overview

This project is built using the **IBM Synthetic Financial Dataset**, a large-scale dataset that simulates real-world financial transactions, customer profiles, and credit card information. The dataset provides a realistic environment for building enterprise-grade analytics and business intelligence solutions.

| Dataset | Records |
|----------|---------:|
| Users | ~2,000 |
| Cards | ~6,000 |
| Transactions | **24+ Million** |
| Final Analytics Dataset | **24+ Million** |

### 📌 Dataset Capabilities

The dataset enables comprehensive business analysis across multiple domains, including:

- 👥 Customer Behavior Analysis
- 💳 Card Performance Analysis
- 🏪 Merchant & Transaction Analysis
- 🚨 Fraud Detection & Risk Analysis
- 📈 KPI Reporting & Business Intelligence
- 📊 Interactive Dashboard Development

The large transaction volume makes this project suitable for demonstrating scalable ETL processing, distributed data transformation, and analytics pipeline design using modern data engineering tools.

---

# 🏗️ Solution Architecture

The project follows a modern analytics architecture that ingests raw data from AWS S3, performs Data Quality Assessment using Python, transforms the data using PySpark and Delta Lake in Databricks, and delivers business insights through Databricks SQL and Power BI.

<p align="center">
<img src="architecture/architecture_diagram.svg" width="1000">
</p>

---

# 🏛️ Medallion Architecture

<p align="center">
<img src="architecture/medallion_architecture.svg" width="800">
</p>

---

# 📁 Project Structure

```text
FinTech-Transaction-Analytics/
│
├── architecture/                 # Architecture diagrams
│   ├── architecture_diagram.svg
│   └── medallion_architecture.svg
│
├── data/                         # Dataset information
│   ├── raw/
│   │   └── DATASET_INFO.md
│   └── processed/
│       └── PROCESSED_DATA.md
│
├── docs/                         # Project documentation
│   ├── Business_Requirement_Document.md
│   ├── Dataset_Overview.md
│   ├── Data_Dictionary.xlsx
│   └── Solution_Architecture.md
│
├── notebooks/                    # Python data quality assessment
│   ├── 01_data_quality_assessment.ipynb
│   ├── config.py
│   ├── utils.py
│   └── databricks_setup/         # Databricks configuration notebooks
│       ├── 01_setup.py
│       └── utilities.py
│
├── pyspark/                      # Databricks PySpark ETL pipeline
│   ├── 01_users_dimension.py
│   ├── 02_cards_dimension.py
│   ├── 03_fact_transactions.py
│   └── 04_create_analytics_dataset.py
│
├── sql/                          # Databricks SQL business analysis
│   ├── 01_kpis.sql
│   ├── 02_customer_analysis.sql
│   ├── 03_card_analysis.sql
│   ├── 04_transaction_analysis.sql
│   ├── 05_merchant_analysis.sql
│   ├── 06_fraud_analysis.sql
│   └── 07_advanced_analysis.sql
│
├── powerbi/                      # Power BI report and dashboard screenshots
│   ├── FinTech_Transaction_Analytics.pbix
│   └── screenshots/
│       ├── executive_dashboard.png
│       ├── customer_insights.png
│       ├── card_performance.png
│       ├── merchant_transaction_analysis.png
│       └── fraud_analysis.png
│
├── README.md                     # Project documentation
├── requirements.txt              # Python dependencies
├── LICENSE                       # MIT License
└── .gitignore                    # Git ignore rules
```

---

# 🔄 ETL Workflow

The platform follows a modern Medallion Architecture to transform raw financial transaction data into an analytics-ready dataset.

### 📥 Source Data
The IBM Synthetic Financial Dataset (users, cards, and **24+ million** transaction records) serves as the raw input for the analytics pipeline.

### ☁️ AWS S3 Data Lake
Raw datasets are uploaded and stored in **AWS S3**, providing a centralized and scalable data lake that acts as the single source of truth.

### 🧹 Python Data Quality Assessment
Before any transformation, **Python (Pandas)** is used to perform comprehensive data quality assessment, including:
- Null value analysis
- Duplicate detection
- Data type validation
- Outlier identification
- Schema consistency checks

### ⚡ Databricks PySpark ETL
Databricks ingests the raw datasets from AWS S3 and processes them using **PySpark**, enabling scalable distributed data transformation.

### 🥉 Bronze Layer
Raw data is loaded into **Delta Lake Bronze tables** with minimal transformation, ensuring complete data traceability and auditability.

### 🥈 Silver Layer
Data is cleaned, standardized, validated, and enriched through feature engineering to create high-quality datasets for downstream processing.

### 🥇 Gold Layer
Business-ready datasets are created by applying business rules and aggregations, making the data suitable for reporting and analytics.

### 📊 Analytics Fact Table
A consolidated analytics fact table is built by integrating **Users**, **Cards**, and **Transactions** datasets, providing a single source for business reporting.

### 💻 Databricks SQL
Business analysis is performed using **Databricks SQL**, enabling KPI reporting, customer analytics, merchant analysis, card performance evaluation, and fraud detection.

### 📈 Power BI Dashboards
Power BI connects directly to **Databricks SQL** to deliver five interactive dashboards that provide actionable business insights and support data-driven decision-making.

---



# 📊 Dashboard Preview

The Power BI report contains five interactive dashboards.

## Executive Overview

![Executive Dashboard](powerbi/screenshots/executive_dashboard.png)

---

## Customer Insights

![Customer Insights](powerbi/screenshots/customer_insights.png)

---

## Card Performance

![Card Performance](powerbi/screenshots/card_performance.png)

---

## Merchant & Transaction Analysis

![Merchant Analysis](powerbi/screenshots/merchant_transaction_analysis.png)

---

## Fraud Analysis

![Fraud Analysis](powerbi/screenshots/fraud_analysis.png)

---

# ⭐ Key Features

- 🏗️ Implemented the **Medallion Architecture (Bronze → Silver → Gold)** using Delta Lake for scalable and structured data processing.
- 🧹 Performed **Data Quality Assessment** using Python (Pandas) before ETL, including null analysis, duplicate detection, schema validation, and data profiling.
- ⚡ Developed a scalable **PySpark ETL pipeline** in Databricks to process and transform **25+ million** financial transaction records.
- 📊 Built a consolidated **Analytics Fact Table** by integrating Users, Cards, and Transactions datasets for business reporting.
- 💻 Performed business analysis using **Databricks SQL**, covering customer behavior, card performance, merchant insights, and fraud analytics.
- 📈 Designed **five interactive Power BI dashboards**, each focused on a specific business domain and key performance indicators (KPIs).
- 👥 Implemented **customer segmentation** using demographic and financial attributes to support behavior-based analysis.
- ☁️ Leveraged **AWS S3** as a centralized data lake for storing and managing raw datasets.
- 📂 Followed a modular, well-documented project structure with reusable ETL notebooks, SQL scripts, and comprehensive documentation.

---

# 💼 Skills Demonstrated

## 🏗️ Data Engineering

- Data Quality Assessment & Profiling
- End-to-End ETL Pipeline Development
- Distributed Data Processing using PySpark
- Data Cleaning, Standardization & Feature Engineering
- Delta Lake Implementation
- Medallion Architecture (Bronze → Silver → Gold)
- Analytics Fact Table Design
- Data Modeling & Schema Management

---

## 📊 Data Analytics

- SQL-Based Business Analysis
- KPI Design & Performance Reporting
- Customer Behavior Analysis
- Merchant & Transaction Analytics
- Card Performance Analysis
- Fraud Detection & Analysis
- Customer Segmentation
- Business Data Storytelling

---

## ☁️ Cloud & Big Data

- AWS S3 Data Lake
- Databricks Platform
- PySpark
- Databricks SQL
- Large-Scale Data Processing (25+ Million Records)

---

## 📈 Business Intelligence

- Interactive Power BI Dashboards
- DAX Measures & KPI Calculations
- Dashboard Design & Visualization
- Data Visualization Best Practices
- Executive Reporting

---

## 💻 Programming & Query Languages

- Python (Pandas)
- SQL

---

## 🔧 Version Control & Documentation

- Git
- GitHub
- Technical Documentation
- Business Requirement Documentation
- Data Dictionary Creation
- Solution Architecture Documentation

---

# 🚀 Future Roadmap

- Apache Airflow Pipeline Automation
- Apache Kafka Streaming
- dbt Integration
- Power BI Service Deployment
- GitHub Actions CI/CD

---

# 👨‍💻 Author

## Nishant Pandey

Aspiring **Data Analyst | Data Engineer**

🔗 **GitHub:** https://github.com/Nishan042004

🔗 **LinkedIn:** https://www.linkedin.com/in/nishant-pandey-48666b254

---

⭐ **If you found this project interesting, feel free to star the repository!**