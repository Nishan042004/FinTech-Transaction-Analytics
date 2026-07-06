-- Databricks notebook source
-- MAGIC %md
-- MAGIC # Merchant Analysis
-- MAGIC
-- MAGIC ## Objective
-- MAGIC
-- MAGIC Analyze merchant performance to identify high-performing merchants, transaction hotspots, and merchant category trends.

-- COMMAND ----------

USE CATALOG fintech_analytics;

USE SCHEMA gold;

-- COMMAND ----------

-- =============================================================================
-- Top 10 Merchants by Revenue
-- =============================================================================

SELECT
    merchant_name,
    ROUND(SUM(amount),2) AS total_revenue
FROM fact_transaction_analytics
GROUP BY merchant_name
ORDER BY total_revenue DESC
LIMIT 10;

-- COMMAND ----------

-- =============================================================================
-- Top Merchant Cities by Revenue
-- =============================================================================

SELECT
    merchant_city,
    ROUND(SUM(amount),2) AS total_revenue,
    COUNT(*) AS total_transactions
FROM fact_transaction_analytics
GROUP BY merchant_city
ORDER BY total_revenue DESC
LIMIT 10;

-- COMMAND ----------

-- =============================================================================
-- Top Merchant States by Revenue
-- =============================================================================

SELECT
    merchant_state,
    ROUND(SUM(amount),2) AS total_revenue,
    COUNT(*) AS total_transactions
FROM fact_transaction_analytics
WHERE merchant_state IS NOT NULL
GROUP BY merchant_state
ORDER BY total_revenue DESC
LIMIT 10;

-- COMMAND ----------

-- =============================================================================
-- Merchant Category Analysis
-- =============================================================================

SELECT
    mcc,
    COUNT(*) AS total_transactions,
    ROUND(SUM(amount),2) AS total_revenue
FROM fact_transaction_analytics
GROUP BY mcc
ORDER BY total_revenue DESC
LIMIT 10;

-- COMMAND ----------

-- =============================================================================
-- Average Transaction Value by Merchant
-- =============================================================================

SELECT
    merchant_name,
    ROUND(AVG(amount),2) AS average_transaction_amount
FROM fact_transaction_analytics
GROUP BY merchant_name
ORDER BY average_transaction_amount DESC
LIMIT 10;