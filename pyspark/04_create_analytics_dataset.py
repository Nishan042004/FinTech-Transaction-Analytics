# Databricks notebook source
# MAGIC %md
# MAGIC # Analytics Dataset
# MAGIC
# MAGIC ## Objective
# MAGIC
# MAGIC Create a final analytics dataset by combining the Gold dimension and fact tables. This dataset will be used for SQL analysis, and Power BI dashboards.

# COMMAND ----------

# MAGIC %run "/Users/nishantpandey202008@gmail.com/FinTech Transaction Analytics/setup_folder/utilities"

# COMMAND ----------

# =============================================================================
# Import Required Libraries
# =============================================================================

from pyspark.sql.functions import *
from pyspark.sql.types import *

# COMMAND ----------

# =============================================================================
# Read Gold Tables
# =============================================================================

users_df = spark.table(f"{catalog_name}.{gold_schema}.dim_users")

cards_df = spark.table(f"{catalog_name}.{gold_schema}.dim_cards")

transactions_df = spark.table(f"{catalog_name}.{gold_schema}.fact")

# COMMAND ----------

# =============================================================================
# Verify Datasets
# =============================================================================

print(f"Users: {users_df.count():,}")
print(f"Cards: {cards_df.count():,}")
print(f"Transactions: {transactions_df.count():,}")

# COMMAND ----------

# =============================================================================
# Create Analytics Dataset
# =============================================================================


analytics_df = (
    transactions_df.alias("t")

    .join(
        users_df.alias("u"),
        col("t.user") == col("u.user"),
        "left"
    )

    .join(
        cards_df.alias("c"),
        (
            (col("t.user") == col("c.user")) &
            (col("t.card") == col("c.card_index"))
        ),
        "left"
    )
)

# COMMAND ----------

analytics_df.display()

# COMMAND ----------

# =============================================================================
# Select Required Columns
# =============================================================================

analytics_df = analytics_df.select(

    # Transaction Details
    col("t.user"),
    col("t.card"),
    col("t.transaction_date"),
    col("t.time"),
    col("t.amount"),
    col("t.amount_category"),
    col("t.use_chip"),
    col("t.is_fraud"),
    col("t.time_of_day"),
    col("t.transaction_month"),
    col("t.transaction_quarter"),

    # Merchant Details
    col("t.merchant_name"),
    col("t.merchant_city"),
    col("t.merchant_state"),
    col("t.zip"),
    col("t.mcc"),
    col("t.errors"),

    # Customer Details
    col("u.person").alias("customer_name"),
    col("u.gender"),
    col("u.city").alias("customer_city"),
    col("u.state").alias("customer_state"),
    col("u.age_category"),
    col("u.income_category"),
    col("u.fico_score"),
    col("u.debt_ratio"),

    # Card Details
    col("c.card_brand"),
    col("c.card_type"),
    col("c.credit_limit"),
    col("c.credit_limit_category"),
    col("c.has_chip"),
    col("c.dark_web_status")
)

# COMMAND ----------

# =============================================================================
# Validate Analytics Dataset
# =============================================================================

analytics_df.printSchema()

display(analytics_df)

# COMMAND ----------

# =============================================================================
# Save Analytics Dataset
# =============================================================================

analytics_df.write \
    .format("delta") \
    .mode("overwrite") \
    .saveAsTable(f"{catalog_name}.{gold_schema}.fact_transaction_analytics")