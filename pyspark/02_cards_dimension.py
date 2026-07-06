# Databricks notebook source
# MAGIC %run "/Users/nishantpandey202008@gmail.com/FinTech Transaction Analytics/setup_folder/utilities"

# COMMAND ----------

# =============================================================================
# Import Required Libraries
# =============================================================================

from pyspark.sql.functions import *
from pyspark.sql.types import *

# COMMAND ----------

# =============================================================================
# Set Active Catalog
# =============================================================================

spark.sql(f"USE CATALOG {catalog_name}")

# COMMAND ----------

# =============================================================================
# Set Active Schema
# =============================================================================

spark.sql(f"USE SCHEMA {bronze_schema}")

# COMMAND ----------

# =============================================================================
# Read Cards Dataset from AWS S3 (Raw Layer)
# =============================================================================

cards_df = (
    spark.read
         .option("header", "true")         
         .option("inferSchema", "true")   
         .csv("s3://fintech-analytics-data-lake-669403678103-ap-south-1-an/raw/sd254_cards.csv")
)

# Display the loaded dataset
cards_df.display()

# COMMAND ----------

# =============================================================================
# Verify Dataset Structure
# =============================================================================

cards_df.printSchema()

print(f"Total Records:{cards_df.count()}")

# COMMAND ----------

# =============================================================================
# Standardize Column Names
# =============================================================================

cards_df=cards_df.toDF(*[
    column.replace(' ','_').lower()
    for column in cards_df.columns

])
cards_df.display()

# COMMAND ----------

cards_bronze_df=cards_df

# COMMAND ----------

# =============================================================================
# Create Bronze Users Table
# =============================================================================


cards_bronze_df.write \
    .format("delta") \
    .mode("overwrite") \
    .saveAsTable(f"{catalog_name}.{bronze_schema}.cards")

# COMMAND ----------

# =============================================================================
# Validate bronze cards Table
# =============================================================================

display(
    spark.table(f"{catalog_name}.{bronze_schema}.cards")
)

# COMMAND ----------

# MAGIC %md
# MAGIC # Silver Layer - Cards Dimension
# MAGIC
# MAGIC ## Objective
# MAGIC
# MAGIC Transform the Bronze cards dataset into a clean and standardized Silver dataset by applying data quality rules such as duplicate removal, whitespace trimming, null value handling, data validation, and data type conversion.

# COMMAND ----------



# COMMAND ----------

# =============================================================================
# Read Bronze cardss Table
# =============================================================================

bronze_cards_df = spark.table(f"{catalog_name}.{bronze_schema}.cards")

display(bronze_cards_df)

# COMMAND ----------

# =============================================================================
# Check Duplicate Records
# =============================================================================

duplicate_records = (
    bronze_cards_df
    .groupBy(bronze_cards_df.columns)
    .count()
    .filter("count > 1")
)

print(f"Duplicate Records: {duplicate_records.count()}")

display(duplicate_records)

# COMMAND ----------

# MAGIC %md
# MAGIC %md
# MAGIC ### Duplicate Record Analysis
# MAGIC
# MAGIC - No duplicate records were identified.
# MAGIC - No duplicate removal was required.

# COMMAND ----------

# =============================================================================
# Check Leading and Trailing Spaces
# =============================================================================

for column in bronze_cards_df.columns:

    space_count = bronze_cards_df.filter(
        col(column) != trim(col(column))
    ).count()

    print(f"{column}: {space_count}")

# COMMAND ----------

# MAGIC
# MAGIC %md
# MAGIC ### Whitespace Check
# MAGIC
# MAGIC - No leading or trailing spaces were found.
# MAGIC - No trimming was required.

# COMMAND ----------

# =============================================================================
# Check Null Values
# =============================================================================


null_summary = bronze_cards_df.select([
    count(when(col(c).isNull(), c)).alias(c)
    for c in bronze_cards_df.columns
])

display(null_summary)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Null Value Check
# MAGIC
# MAGIC - No null values were found in the cards dataset.
# MAGIC - No null value handling was required.

# COMMAND ----------

# =============================================================================
# Convert Credit Limit to Numeric
# =============================================================================

bronze_cards_df = bronze_cards_df.withColumn(
    "credit_limit",
    regexp_replace(col("credit_limit"), "[$,]", "").cast("double")
)

# COMMAND ----------

# =============================================================================
# Convert Date Columns
# =============================================================================

bronze_cards_df = (
    bronze_cards_df
    .withColumn("expires", to_date(col("expires"), "MM/yyyy"))
    .withColumn("acct_open_date", to_date(col("acct_open_date"), "MM/yyyy"))
)

# COMMAND ----------

# =============================================================================
# Standardize Boolean Columns
# =============================================================================

bronze_cards_df = (
    bronze_cards_df
    .withColumn("has_chip", lower(col("has_chip")))
    .withColumn("card_on_dark_web", lower(col("card_on_dark_web")))
)

# COMMAND ----------

# =============================================================================
# Validate Updated Schema
# =============================================================================

bronze_cards_df.printSchema()

display(bronze_cards_df)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Data Type Conversion
# MAGIC
# MAGIC - Converted `credit_limit` from string to numeric.
# MAGIC - Converted date columns to date format.
# MAGIC - Standardized categorical values for consistency.

# COMMAND ----------

# =============================================================================
# Create Silver cards DataFrame
# =============================================================================

silver_cards_df = bronze_cards_df

# COMMAND ----------

# =============================================================================
# Save Silver cards Table
# =============================================================================

silver_cards_df.write \
    .format("delta") \
    .mode("overwrite") \
    .saveAsTable(f"{catalog_name}.{silver_schema}.cards")

# COMMAND ----------

# =============================================================================
# Validate Silver cards Table
# =============================================================================

display(
    spark.table(f"{catalog_name}.{silver_schema}.cards")
)

# COMMAND ----------

# MAGIC %md
# MAGIC # Gold Layer - Cards Dimension
# MAGIC
# MAGIC ## Objective
# MAGIC
# MAGIC Create the final Cards Dimension table for reporting and analytics. The Gold layer contains clean, business-ready card information that can be directly used for Athena queries and Power BI dashboards.

# COMMAND ----------

# =============================================================================
# Read Silver cards Table
# =============================================================================

silver_cards_df = spark.table(f"{catalog_name}.{silver_schema}.cards")

display(silver_cards_df)

# COMMAND ----------

# =============================================================================
# Create Gold Cards Dimension
# =============================================================================

gold_cards_df = (
    silver_cards_df

    # Credit Limit Category
    .withColumn(
        "credit_limit_category",
        when(col("credit_limit") < 10000, "Low")
        .when(col("credit_limit") < 50000, "Medium")
        .otherwise("High")
    )

    # Card Status
    .withColumn(
        "chip_enabled",
        when(col("has_chip") == "yes", "Yes")
        .otherwise("No")
    )

    # Dark Web Status
    .withColumn(
        "dark_web_status",
        when(col("card_on_dark_web") == "yes", "Compromised")
        .otherwise("Safe")
    )
)

# COMMAND ----------

gold_cards_df.display()

# COMMAND ----------

gold_cards_df.write \
    .format("delta") \
    .mode("overwrite") \
    .saveAsTable(f"{catalog_name}.{gold_schema}.dim_cards")

# COMMAND ----------

# =============================================================================
# Validate Gold Table
# =============================================================================

display(
    spark.table(f"{catalog_name}.{gold_schema}.dim_cards")
)