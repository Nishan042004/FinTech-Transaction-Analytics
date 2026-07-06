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
# Read Users Dataset from AWS S3 (Raw Layer)
# =============================================================================

users_df = (
    spark.read
         .option("header", "true")          
         .option("inferSchema", "true")     
         .csv("s3://fintech-analytics-data-lake-669403678103-ap-south-1-an/raw/sd254_users.csv")
)

# Display the loaded dataset
display(users_df)

# COMMAND ----------

# =============================================================================
# Verify Dataset Structure
# =============================================================================

# Display the schema
users_df.printSchema()

# Display total record count
print(f"Total Records: {users_df.count()}")

# COMMAND ----------

# =============================================================================
# Standardize Column Names
# =============================================================================

users_df=users_df.toDF(
        *[
            column.lower()
                  .replace(" - ", "_")
                  .replace(" ", "_")
            for column in users_df.columns
        ])
users_df.display()


# COMMAND ----------

users_bronze_df=users_df

# COMMAND ----------

# =============================================================================
# Create User ID
# =============================================================================

from pyspark.sql.functions import monotonically_increasing_id, row_number
from pyspark.sql.window import Window

window = Window.orderBy(monotonically_increasing_id())

users_bronze_df = users_bronze_df.withColumn(
    "user",
    row_number().over(window) - 1
)

# COMMAND ----------

# =============================================================================
# Create Bronze Users Table
# =============================================================================


users_bronze_df.write \
    .format("delta") \
    .mode("overwrite") \
    .saveAsTable(f"{catalog_name}.{bronze_schema}.users")

# COMMAND ----------

# =============================================================================
# Validate bronze Users Table
# =============================================================================

display(
    spark.table(f"{catalog_name}.{bronze_schema}.users")
)

# COMMAND ----------

# MAGIC %md
# MAGIC # Silver Layer - Users Dimension
# MAGIC
# MAGIC ## Objective
# MAGIC
# MAGIC Transform the Bronze users dataset into a clean and standardized Silver dataset by applying data quality rules such as duplicate removal, whitespace trimming, null value handling, and data type conversion.

# COMMAND ----------

# =============================================================================
# Read Bronze Users Table
# =============================================================================

bronze_users_df = spark.table(f"{catalog_name}.{bronze_schema}.users")

display(bronze_users_df)

# COMMAND ----------

# =============================================================================
# Check Duplicate Records
# =============================================================================

duplicate_records = (
    bronze_users_df
    .groupBy(bronze_users_df.columns)
    .count()
    .filter("count > 1")
)

print(f"Duplicate Records: {duplicate_records.count()}")

display(duplicate_records)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Duplicate Record Analysis
# MAGIC
# MAGIC - No duplicate records were identified.
# MAGIC - No duplicate removal was required.

# COMMAND ----------

# =============================================================================
# Check Leading and Trailing Spaces
# =============================================================================


for column in bronze_users_df.columns:

    space_count = bronze_users_df.filter(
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


null_summary = bronze_users_df.select([
    count(when(col(c).isNull(), c)).alias(c)
    for c in bronze_users_df.columns
])

display(null_summary)

# COMMAND ----------

### Null Value Check

- Only the `apartment` column contains null values.
- The null values are valid and will be retained, as not every customer has an apartment number.

# COMMAND ----------

# =============================================================================
# Convert Financial Columns to Numeric
# =============================================================================

bronze_users_df = (
    bronze_users_df
    .withColumn(
        "per_capita_income_zipcode",
        regexp_replace(col("per_capita_income_zipcode"), "[$,]", "").cast("double")
    )
    .withColumn(
        "yearly_income_person",
        regexp_replace(col("yearly_income_person"), "[$,]", "").cast("double")
    )
    .withColumn(
        "total_debt",
        regexp_replace(col("total_debt"), "[$,]", "").cast("double")
    )
)

# COMMAND ----------

bronze_users_df.printSchema()

# COMMAND ----------

# MAGIC %md
# MAGIC ### Data Type Conversion
# MAGIC
# MAGIC - Financial columns were converted from string to numeric.
# MAGIC - Currency symbols (`$`) and commas (`,`) were removed before conversion.

# COMMAND ----------

# =============================================================================
# Create Silver Users DataFrame
# =============================================================================

silver_users_df = bronze_users_df

# COMMAND ----------

# =============================================================================
# Save Silver Users Table
# =============================================================================

silver_users_df.write \
    .format("delta") \
    .mode("overwrite") \
    .saveAsTable(f"{catalog_name}.{silver_schema}.users")

# COMMAND ----------

# =============================================================================
# Validate Silver Users Table
# =============================================================================

display(
    spark.table(f"{catalog_name}.{silver_schema}.users")
)

# COMMAND ----------

# MAGIC %md
# MAGIC # Gold Layer - Users Dimension
# MAGIC
# MAGIC ## Objective
# MAGIC
# MAGIC Create the final Users Dimension table for reporting and analytics. The Gold layer contains clean, business-ready data that can be directly consumed by Athena and Power BI.

# COMMAND ----------

# =============================================================================
# Read Silver Users Table
# =============================================================================

silver_users_df = spark.table(f"{catalog_name}.{silver_schema}.users")

display(silver_users_df)

# COMMAND ----------

# =============================================================================
# Create Gold Users Dimension
# =============================================================================

gold_users_df =silver_users_df

# COMMAND ----------

# =============================================================================
# Create Gold Users Dimension
# =============================================================================

gold_users_df = (
    silver_users_df

    # Customer Age Category
    .withColumn(
        "age_category",
        when(col("current_age") < 25, "Young Adult")
        .when(col("current_age") < 45, "Adult")
        .when(col("current_age") < 60, "Middle Aged")
        .otherwise("Senior Citizen")
    )

    # Income Category
    .withColumn(
        "income_category",
        when(col("yearly_income_person") < 50000, "Low Income")
        .when(col("yearly_income_person") < 100000, "Middle Income")
        .otherwise("High Income")
    )

    # Debt Ratio
    .withColumn(
        "debt_ratio",
        round(col("total_debt") / col("yearly_income_person"), 2)
    )
)

# COMMAND ----------

gold_users_df.display()

# COMMAND ----------

gold_users_df.write \
    .format("delta") \
    .mode("overwrite") \
    .saveAsTable(f"{catalog_name}.{gold_schema}.dim_users")

# COMMAND ----------

# =============================================================================
# Validate Gold Table
# =============================================================================

display(
    spark.table(f"{catalog_name}.{gold_schema}.dim_users")
)