-- Databricks notebook source
-- MAGIC %md
-- MAGIC # Fraud Analysis
-- MAGIC
-- MAGIC ## Objective
-- MAGIC
-- MAGIC Analyze fraudulent transactions to identify fraud patterns, high-risk customer segments, and transaction characteristics associated with fraudulent activity.

-- COMMAND ----------

USE CATALOG fintech_analytics;

USE SCHEMA gold;

-- COMMAND ----------

-- =============================================================================
-- Fraud Rate by Card Brand
-- =============================================================================

SELECT
    card_brand,
    COUNT(CASE WHEN is_fraud = 'Yes' THEN 1 END) AS fraud_transactions,
    COUNT(*) AS total_transactions,
    ROUND(
        COUNT(CASE WHEN is_fraud = 'Yes' THEN 1 END) * 100.0 / COUNT(*),
        2
    ) AS fraud_rate_percentage
FROM fact_transaction_analytics
GROUP BY card_brand
ORDER BY fraud_rate_percentage DESC;

-- COMMAND ----------

-- =============================================================================
-- Fraud by Amount Category
-- =============================================================================

SELECT
    amount_category,
    COUNT(*) AS fraud_transactions,
    ROUND(SUM(amount),2) AS fraud_amount
FROM fact_transaction_analytics
WHERE is_fraud = 'Yes'
GROUP BY amount_category
ORDER BY fraud_amount DESC;

-- COMMAND ----------

-- =============================================================================
-- Top Merchant Cities with Fraud
-- =============================================================================

SELECT
    merchant_city,
    COUNT(*) AS fraud_transactions
FROM fact_transaction_analytics
WHERE is_fraud = 'Yes'
GROUP BY merchant_city
ORDER BY fraud_transactions DESC
LIMIT 10;

-- COMMAND ----------

-- =============================================================================
-- Fraud by Transaction Method
-- =============================================================================

SELECT
    use_chip,
    COUNT(*) AS fraud_transactions
FROM fact_transaction_analytics
WHERE is_fraud = 'Yes'
GROUP BY use_chip
ORDER BY fraud_transactions DESC;

-- COMMAND ----------

-- =============================================================================
-- Fraud by Time of Day
-- =============================================================================

SELECT
    time_of_day,
    COUNT(*) AS fraud_transactions,
    ROUND(SUM(amount),2) AS fraud_amount
FROM fact_transaction_analytics
WHERE is_fraud = 'Yes'
GROUP BY time_of_day
ORDER BY fraud_transactions DESC;