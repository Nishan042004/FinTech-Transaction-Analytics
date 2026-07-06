-- Databricks notebook source
-- MAGIC %md
-- MAGIC # Advanced SQL Analysis
-- MAGIC
-- MAGIC ## Objective
-- MAGIC
-- MAGIC Apply advanced SQL techniques such as Common Table Expressions (CTEs) and Window Functions to perform customer ranking, merchant ranking, cumulative revenue analysis, and revenue contribution calculations.

-- COMMAND ----------

USE CATALOG fintech_analytics;

USE SCHEMA gold;

-- COMMAND ----------

-- =============================================================================
-- Top 10 Customers by Total Spending
-- =============================================================================

WITH customer_spending AS (

    SELECT
        user,
        customer_name,
        ROUND(SUM(amount),2) AS total_spent
    FROM fact_transaction_analytics
    GROUP BY user, customer_name

)

SELECT
    *,
    RANK() OVER (ORDER BY total_spent DESC) AS customer_rank
FROM customer_spending
LIMIT 10;

-- COMMAND ----------

-- =============================================================================
-- Merchant Revenue Ranking
-- =============================================================================

WITH merchant_revenue AS (

    SELECT
        merchant_name,
        ROUND(SUM(amount),2) AS total_revenue
    FROM fact_transaction_analytics
    GROUP BY merchant_name

)

SELECT
    *,
    DENSE_RANK() OVER (ORDER BY total_revenue DESC) AS merchant_rank
FROM merchant_revenue
LIMIT 10;

-- COMMAND ----------

-- =============================================================================
-- Monthly Running Revenue
-- =============================================================================

WITH monthly_revenue AS (

    SELECT
        transaction_month,
        ROUND(SUM(amount),2) AS revenue
    FROM fact_transaction_analytics
    GROUP BY transaction_month

)

SELECT
    transaction_month,
    revenue,
    SUM(revenue) OVER (
        ORDER BY transaction_month
    ) AS running_revenue
FROM monthly_revenue
ORDER BY transaction_month;

-- COMMAND ----------

-- =============================================================================
-- Revenue Contribution by Card Brand
-- =============================================================================

WITH brand_revenue AS (

    SELECT
        card_brand,
        SUM(amount) AS total_revenue
    FROM fact_transaction_analytics
    GROUP BY card_brand

)

SELECT
    card_brand,
    ROUND(total_revenue,2) AS total_revenue,
    ROUND(
        total_revenue * 100.0 /
        SUM(total_revenue) OVER (),
        2
    ) AS revenue_percentage
FROM brand_revenue
ORDER BY total_revenue DESC;

-- COMMAND ----------

-- =============================================================================
-- Highest Spending Customer in Each State
-- =============================================================================

WITH customer_state_spending AS (

    SELECT
        customer_state,
        user,
        customer_name,
        ROUND(SUM(amount),2) AS total_spent
    FROM fact_transaction_analytics
    GROUP BY
        customer_state,
        user,
        customer_name

)

SELECT
    customer_state,
    customer_name,
    total_spent
FROM (

    SELECT
        *,
        ROW_NUMBER() OVER (
            PARTITION BY customer_state
            ORDER BY total_spent DESC
        ) AS rn
    FROM customer_state_spending

) ranked

WHERE rn = 1
ORDER BY total_spent DESC;