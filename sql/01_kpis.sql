-- Databricks notebook source
-- MAGIC %md
-- MAGIC # KPI Analysis
-- MAGIC
-- MAGIC ## Objective
-- MAGIC
-- MAGIC Analyze key business performance indicators (KPIs) from the final analytics dataset. These metrics provide an overview of transaction volume, revenue, customer activity, and fraud trends.

-- COMMAND ----------

USE CATALOG fintech_analytics;

USE SCHEMA gold;

-- COMMAND ----------

SELECT *
FROM fact_transaction_analytics
LIMIT 10;

-- COMMAND ----------

-- =============================================================================
-- Total Transactions
-- =============================================================================

SELECT
    COUNT(*) AS total_transactions
FROM fact_transaction_analytics;

-- COMMAND ----------


-- =============================================================================
-- Total Revenue
-- =============================================================================

SELECT
    ROUND(SUM(amount),2) AS total_revenue
FROM fact_transaction_analytics;

-- COMMAND ----------

-- =============================================================================
-- Average Transaction Amount
-- =============================================================================

SELECT
    ROUND(AVG(amount),2) AS average_transaction_amount
FROM fact_transaction_analytics;

-- COMMAND ----------

-- =============================================================================
-- Total Customers
-- =============================================================================

SELECT
    COUNT(DISTINCT user) AS total_customers
FROM fact_transaction_analytics;

-- COMMAND ----------


-- =============================================================================
-- Total Cards Used
-- =============================================================================

SELECT
    COUNT(DISTINCT CONCAT(user,'-',card)) AS total_cards_used
FROM fact_transaction_analytics;

-- COMMAND ----------

-- =============================================================================
-- Fraud Transactions
-- =============================================================================

SELECT
    COUNT(*) AS fraud_transactions
FROM fact_transaction_analytics
WHERE is_fraud='Yes';

-- COMMAND ----------

-- =============================================================================
-- Genuine Transactions
-- =============================================================================

SELECT
    COUNT(*) AS genuine_transactions
FROM fact_transaction_analytics
WHERE is_fraud='No';

-- COMMAND ----------

-- =============================================================================
-- Fraud Rate
-- =============================================================================

SELECT
    ROUND(
        COUNT(CASE WHEN is_fraud='Yes' THEN 1 END)*100.0
        /COUNT(*),
        2
    ) AS fraud_rate_percentage
FROM fact_transaction_analytics;

-- COMMAND ----------

-- =============================================================================
-- Revenue by Fraud Status
-- =============================================================================

SELECT
    is_fraud,
    ROUND(SUM(amount),2) AS total_revenue
FROM fact_transaction_analytics
GROUP BY is_fraud;

-- COMMAND ----------

-- =============================================================================
-- Transaction Amount Summary
-- =============================================================================

SELECT
    MIN(amount) AS minimum_transaction,
    MAX(amount) AS maximum_transaction,
    ROUND(AVG(amount),2) AS average_transaction
FROM fact_transaction_analytics;

-- COMMAND ----------

-- =============================================================================
-- KPI Summary
-- =============================================================================

SELECT
    COUNT(*) AS total_transactions,
    COUNT(DISTINCT user) AS total_customers,
    ROUND(SUM(amount),2) AS total_revenue,
    ROUND(AVG(amount),2) AS average_transaction_amount,
    ROUND(
        COUNT(CASE WHEN is_fraud='Yes' THEN 1 END)*100.0
        /COUNT(*),
        2
    ) AS fraud_rate_percentage
FROM fact_transaction_analytics;