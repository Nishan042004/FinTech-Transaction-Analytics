-- Databricks notebook source
-- MAGIC %md
-- MAGIC # Transaction Analysis
-- MAGIC
-- MAGIC ## Objective
-- MAGIC
-- MAGIC Analyze transaction patterns over time to identify spending trends, seasonal behavior, transaction volume, and customer purchasing habits.

-- COMMAND ----------

USE CATALOG fintech_analytics;

USE SCHEMA gold;

-- COMMAND ----------

-- =============================================================================
-- Monthly Transaction Trend
-- =============================================================================

SELECT
    transaction_month,
    COUNT(*) AS total_transactions,
    ROUND(SUM(amount),2) AS total_revenue
FROM fact_transaction_analytics
GROUP BY transaction_month
ORDER BY transaction_month;

-- COMMAND ----------

-- =============================================================================
-- Quarterly Transaction Trend
-- =============================================================================

SELECT
    transaction_quarter,
    COUNT(*) AS total_transactions,
    ROUND(SUM(amount),2) AS total_revenue
FROM fact_transaction_analytics
GROUP BY transaction_quarter
ORDER BY transaction_quarter;

-- COMMAND ----------

-- =============================================================================
-- Time of Day Analysis
-- =============================================================================

SELECT
    time_of_day,
    COUNT(*) AS total_transactions,
    ROUND(SUM(amount),2) AS total_revenue
FROM fact_transaction_analytics
GROUP BY time_of_day
ORDER BY total_revenue DESC;

-- COMMAND ----------

-- =============================================================================
-- Transaction Amount Category
-- =============================================================================

SELECT
    amount_category,
    COUNT(*) AS total_transactions,
    ROUND(SUM(amount),2) AS total_revenue,
    ROUND(AVG(amount),2) AS average_transaction
FROM fact_transaction_analytics
GROUP BY amount_category
ORDER BY total_revenue DESC;

-- COMMAND ----------

-- =============================================================================
-- Transaction Method Analysis
-- =============================================================================

SELECT
    use_chip,
    COUNT(*) AS total_transactions,
    ROUND(SUM(amount),2) AS total_revenue
FROM fact_transaction_analytics
GROUP BY use_chip
ORDER BY total_transactions DESC;

-- COMMAND ----------

-- =============================================================================
-- Transaction Errors Analysis
-- =============================================================================

SELECT
    errors,
    COUNT(*) AS total_transactions
FROM fact_transaction_analytics
GROUP BY errors
ORDER BY total_transactions DESC;

-- COMMAND ----------

-- =============================================================================
-- Top 10 Highest Value Transactions
-- =============================================================================

SELECT
    customer_name,
    merchant_city,
    amount
FROM fact_transaction_analytics
ORDER BY amount DESC
LIMIT 10;

-- COMMAND ----------

-- =============================================================================
-- Monthly and Quarterly Summary
-- =============================================================================

SELECT
    transaction_quarter,
    transaction_month,
    COUNT(*) AS total_transactions,
    ROUND(SUM(amount),2) AS total_revenue
FROM fact_transaction_analytics
GROUP BY
    transaction_quarter,
    transaction_month
ORDER BY
    transaction_quarter,
    transaction_month;

-- COMMAND ----------

