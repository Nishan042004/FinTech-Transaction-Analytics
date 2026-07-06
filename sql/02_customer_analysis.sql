-- Databricks notebook source
-- MAGIC %md
-- MAGIC # Customer Analysis
-- MAGIC
-- MAGIC ## Objective
-- MAGIC
-- MAGIC Analyze customer demographics and spending behavior to identify key customer segments, purchasing patterns, and revenue contribution.

-- COMMAND ----------

USE CATALOG fintech_analytics;

USE SCHEMA gold;

-- COMMAND ----------

SELECT *
FROM fact_transaction_analytics
LIMIT 10;

-- COMMAND ----------

-- =============================================================================
-- Customer Distribution by Gender
-- =============================================================================

SELECT
    gender,
    COUNT(DISTINCT user) AS total_customers
FROM fact_transaction_analytics
GROUP BY gender
ORDER BY total_customers DESC;

-- COMMAND ----------

-- =============================================================================
-- Revenue by Gender
-- =============================================================================

SELECT
    gender,
    ROUND(SUM(amount),2) AS total_revenue
FROM fact_transaction_analytics
GROUP BY gender
ORDER BY total_revenue DESC;

-- COMMAND ----------

-- =============================================================================
-- Revenue by Age Category
-- =============================================================================

SELECT
    age_category,
    ROUND(SUM(amount),2) AS total_revenue
FROM fact_transaction_analytics
GROUP BY age_category
ORDER BY total_revenue DESC;

-- COMMAND ----------

-- =============================================================================
-- Revenue by Income Category
-- =============================================================================

SELECT
    income_category,
    ROUND(SUM(amount),2) AS total_revenue
FROM fact_transaction_analytics
GROUP BY income_category
ORDER BY total_revenue DESC;

-- COMMAND ----------

-- =============================================================================
-- Top 10 Customers by Spending
-- =============================================================================

SELECT
    user,
    customer_name,
    ROUND(SUM(amount),2) AS total_spent
FROM fact_transaction_analytics
GROUP BY
    user,
    customer_name
ORDER BY total_spent DESC
LIMIT 10;

-- COMMAND ----------

-- =============================================================================
-- Average Spending by Age Category
-- =============================================================================

SELECT
    age_category,
    ROUND(AVG(amount),2) AS average_transaction
FROM fact_transaction_analytics
GROUP BY age_category
ORDER BY average_transaction DESC;

-- COMMAND ----------

-- =============================================================================
-- Customer Distribution by State
-- =============================================================================

SELECT
    customer_state,
    COUNT(DISTINCT user) AS total_customers
FROM fact_transaction_analytics
GROUP BY customer_state
ORDER BY total_customers DESC;

-- COMMAND ----------

-- =============================================================================
-- Revenue by Customer State
-- =============================================================================

SELECT
    customer_state,
    ROUND(SUM(amount),2) AS total_revenue
FROM fact_transaction_analytics
GROUP BY customer_state
ORDER BY total_revenue DESC
LIMIT 10;

-- COMMAND ----------

-- =============================================================================
-- Customer Segment Summary
-- =============================================================================

SELECT
    age_category,
    income_category,
    COUNT(DISTINCT user) AS total_customers,
    ROUND(SUM(amount),2) AS total_revenue
FROM fact_transaction_analytics
GROUP BY
    age_category,
    income_category
ORDER BY total_revenue DESC;