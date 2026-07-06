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
# Read fact_transactions Dataset from AWS S3 (Raw Layer)
# =============================================================================

fact_df = (
    spark.read
         .option("header", "true")          
         .option("inferSchema", "true")     
         .csv("s3://fintech-analytics-data-lake-669403678103-ap-south-1-an/raw/credit_card_transactions-ibm_v2.csv")
)

# Display the loaded dataset
display(fact_df)

# COMMAND ----------

# =============================================================================
# Verify Dataset Structure
# =============================================================================

# Display the schema
fact_df.printSchema()

# Display total record count
print(f"Total Records: {fact_df.count()}")

# COMMAND ----------

# =============================================================================
# Standardize Column Names
# =============================================================================

fact_df=fact_df.toDF(*[
    column.lower()
          .replace(' ','_')
          .replace('?','')
    for column in fact_df.columns
])

fact_df.display()

# COMMAND ----------

fact_bronze_df=fact_df

# COMMAND ----------

# =============================================================================
# Create Bronze fact Table
# =============================================================================


fact_bronze_df.write \
    .format("delta") \
    .mode("overwrite") \
    .saveAsTable(f"{catalog_name}.{bronze_schema}.fact")

# COMMAND ----------

# =============================================================================
# Validate bronze fact Table
# =============================================================================

display(
    spark.table(f"{catalog_name}.{bronze_schema}.fact")
)

# COMMAND ----------

# MAGIC %md
# MAGIC # Silver Layer - Transactions Fact
# MAGIC
# MAGIC ## Objective
# MAGIC
# MAGIC Transform the Bronze transactions dataset into a clean and standardized Silver dataset by applying data quality rules such as duplicate removal, whitespace trimming, null value handling, data type conversion, and value standardization.

# COMMAND ----------

# =============================================================================
# Read Bronze fact Table
# =============================================================================

bronze_fact_df = spark.table(f"{catalog_name}.{bronze_schema}.fact")

display(bronze_fact_df)

# COMMAND ----------

# =============================================================================
# Check Duplicate Records
# =============================================================================

duplicate_records = (
    bronze_fact_df
    .groupBy(bronze_fact_df.columns)
    .count()
    .filter("count > 1")
)

print(f"Duplicate Records: {duplicate_records.count()}")

display(duplicate_records)

# COMMAND ----------

# =============================================================================
# Remove Duplicate Records
# =============================================================================

silver_fact_df = bronze_fact_df.dropDuplicates()

print(f"Records after removing duplicates: {silver_fact_df.count()}")

# COMMAND ----------

# MAGIC %md
# MAGIC ### Duplicate Record Analysis
# MAGIC
# MAGIC - A total of **66 duplicate records** were identified.
# MAGIC - The duplicate records were exact duplicates and were removed before creating the Silver dataset.

# COMMAND ----------

# =============================================================================
# Check Leading and Trailing Spaces
# =============================================================================


for column in silver_fact_df.columns:

    space_count = silver_fact_df.filter(
        col(column) != trim(col(column))
    ).count()

    print(f"{column}: {space_count}")

# COMMAND ----------

# MAGIC %md
# MAGIC ### Whitespace Check
# MAGIC
# MAGIC - No leading or trailing spaces were found.
# MAGIC - No trimming was required.

# COMMAND ----------

# =============================================================================
# Check Null Values
# =============================================================================


null_summary = silver_fact_df.select([
    count(when(col(c).isNull(), c)).alias(c)
    for c in silver_fact_df.columns
])

display(null_summary)

# COMMAND ----------

# =============================================================================
# Handle Null Values
# =============================================================================

silver_fact_df = silver_fact_df.fillna({
    "errors": "No Error"
})

# COMMAND ----------

silver_fact_df.limit(20).display()

# COMMAND ----------

# MAGIC %md
# MAGIC ### Null Value Check
# MAGIC
# MAGIC - Null values in `merchant_state` and `zip` are retained, as they represent unavailable location information.
# MAGIC - Null values in the `errors` column were replaced with **"No Error"** to improve readability and reporting.

# COMMAND ----------

# =============================================================================
# Apply Silver Transformations
# =============================================================================

silver_fact_df = (
    silver_fact_df
    .withColumn(
        "amount",
        regexp_replace(col("amount"), "[$,]", "").cast("double")
    )
    .withColumn(
        "use_chip",
        initcap(lower(col("use_chip")))
    )
    .withColumn(
        "is_fraud",
        initcap(lower(col("is_fraud")))
    )
    .withColumn(
        "transaction_date",
        to_date(concat_ws("-", col("year"), col("month"), col("day")))
    )
)

silver_fact_df.limit(20).display()

# COMMAND ----------

# =============================================================================
# Save Silver Transactions Table
# =============================================================================

silver_fact_df.write \
    .format("delta") \
    .mode("overwrite") \
    .saveAsTable(f"{catalog_name}.{silver_schema}.fact")

# COMMAND ----------

display(
    spark.table(f"{catalog_name}.{silver_schema}.fact")
)

# COMMAND ----------

# MAGIC %md
# MAGIC # Gold Layer - Transactions Fact
# MAGIC
# MAGIC ## Objective
# MAGIC
# MAGIC Create the final Transactions Fact table by enriching the cleaned transaction data with business-friendly attributes for analytics and reporting.

# COMMAND ----------

# =============================================================================
# Read Silver fact Table
# =============================================================================

silver_fact_df = spark.table(f"{catalog_name}.{silver_schema}.fact")

display(silver_fact_df)

# COMMAND ----------

# =============================================================================
# Create Gold Transactions Fact Table
# =============================================================================

gold_fact_df = (
    silver_fact_df

    # Transaction Amount Category
    .withColumn(
        "amount_category",
        when(col("amount") < 100, "Low")
        .when(col("amount") < 1000, "Medium")
        .otherwise("High")
    )

    # Time of Day
    .withColumn(
        "time_of_day",
        when(hour(col("time")) < 12, "Morning")
        .when(hour(col("time")) < 17, "Afternoon")
        .when(hour(col("time")) < 21, "Evening")
        .otherwise("Night")
    )

    # Transaction Quarter
    .withColumn(
        "transaction_quarter",
        quarter(col("transaction_date"))
    )

    # Transaction Month
    .withColumn(
        "transaction_month",
        month(col("transaction_date"))
    )
)

# COMMAND ----------

gold_fact_df.display()

# COMMAND ----------

# =============================================================================
# Save Gold Transactions Fact Table
# =============================================================================

gold_fact_df.write \
    .format("delta") \
    .mode("overwrite") \
    .saveAsTable(f"{catalog_name}.{gold_schema}.fact")

# COMMAND ----------

# MAGIC %md
# MAGIC ### Gold Layer Completed
# MAGIC
# MAGIC - Created the final `fact` table.
# MAGIC - Added business attributes to simplify reporting and dashboard creation.