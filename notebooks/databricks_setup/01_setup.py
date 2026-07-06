# Databricks notebook source
# MAGIC %sql
# MAGIC CREATE CATALOG IF NOT EXISTS fintech_analytics;
# MAGIC USE CATALOG fintech_analytics;

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE SCHEMA IF NOT EXISTS fintech_analytics.gold;
# MAGIC CREATE SCHEMA IF NOT EXISTS fintech_analytics.silver;
# MAGIC CREATE SCHEMA IF NOT EXISTS fintech_analytics.bronze;