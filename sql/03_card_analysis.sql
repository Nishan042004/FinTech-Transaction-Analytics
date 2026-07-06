-- Databricks notebook source
-- MAGIC %md
-- MAGIC # Card Analysis
-- MAGIC
-- MAGIC ## Objective
-- MAGIC
-- MAGIC Analyze card usage, card types, credit limits, and card security to understand customer card preferences and identify potential business opportunities.

-- COMMAND ----------

USE CATALOG fintech_analytics;

USE SCHEMA gold;

-- COMMAND ----------


-- =============================================================================
-- Card Brand Distribution
-- =============================================================================

SELECT
    card_brand,
    COUNT(*) AS total_transactions
FROM fact_transaction_analytics
GROUP BY card_brand
ORDER BY total_transactions DESC;

-- COMMAND ----------

-- =============================================================================
-- Revenue by Card Brand
-- =============================================================================

SELECT
    card_brand,
    ROUND(SUM(amount),2) AS total_revenue
FROM fact_transaction_analytics
GROUP BY card_brand
ORDER BY total_revenue DESC;

-- COMMAND ----------

-- =============================================================================
-- Card Type Analysis
-- =============================================================================

SELECT
    card_type,
    COUNT(*) AS total_transactions,
    ROUND(SUM(amount),2) AS total_revenue
FROM fact_transaction_analytics
GROUP BY card_type
ORDER BY total_revenue DESC;

-- COMMAND ----------

-- =============================================================================
-- Credit Limit Category Analysis
-- =============================================================================

SELECT
    credit_limit_category,
    COUNT(*) AS total_transactions,
    ROUND(SUM(amount),2) AS total_revenue
FROM fact_transaction_analytics
GROUP BY credit_limit_category
ORDER BY total_revenue DESC;

-- COMMAND ----------

-- =============================================================================
-- Chip Usage Analysis
-- =============================================================================

SELECT
    has_chip,
    COUNT(*) AS total_transactions,
    ROUND(SUM(amount),2) AS total_revenue
FROM fact_transaction_analytics
GROUP BY has_chip;

-- COMMAND ----------

-- =============================================================================
-- Card Security Analysis
-- =============================================================================

SELECT
    dark_web_status,
    COUNT(*) AS total_transactions,
    ROUND(SUM(amount),2) AS total_revenue
FROM fact_transaction_analytics
GROUP BY dark_web_status;

-- COMMAND ----------

-- =============================================================================
-- Average Credit Limit by Card Brand
-- =============================================================================

SELECT
    card_brand,
    ROUND(AVG(credit_limit),2) AS average_credit_limit
FROM fact_transaction_analytics
GROUP BY card_brand
ORDER BY average_credit_limit DESC;

-- COMMAND ----------

-- =============================================================================
-- Card Brand and Type Summary
-- =============================================================================

SELECT
    card_brand,
    card_type,
    COUNT(*) AS total_transactions,
    ROUND(SUM(amount),2) AS total_revenue
FROM fact_transaction_analytics
GROUP BY
    card_brand,
    card_type
ORDER BY total_revenue DESC;