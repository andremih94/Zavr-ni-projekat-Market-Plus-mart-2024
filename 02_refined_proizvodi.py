# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "6"
# ///
# MAGIC %sql
# MAGIC CREATE SCHEMA IF NOT EXISTS workspace.projekat_refined;
# MAGIC
# MAGIC CREATE TABLE IF NOT EXISTS workspace.projekat_refined.proizvodi (
# MAGIC     product_id STRING,
# MAGIC     naziv STRING,
# MAGIC     kategorija STRING,
# MAGIC     cena DOUBLE
# MAGIC );

# COMMAND ----------

# MAGIC %sql
# MAGIC MERGE INTO workspace.projekat_refined.proizvodi AS t
# MAGIC USING (
# MAGIC     SELECT DISTINCT
# MAGIC         product_id,
# MAGIC         name AS naziv,
# MAGIC         category AS kategorija,
# MAGIC         CAST(price AS DOUBLE) AS cena
# MAGIC     FROM workspace.projekat_raw.proizvodi
# MAGIC     WHERE izvorni_fajl = (SELECT MAX(izvorni_fajl) FROM workspace.projekat_raw.proizvodi)
# MAGIC ) AS s
# MAGIC ON t.product_id = s.product_id
# MAGIC WHEN MATCHED THEN UPDATE SET *
# MAGIC WHEN NOT MATCHED THEN INSERT *;
