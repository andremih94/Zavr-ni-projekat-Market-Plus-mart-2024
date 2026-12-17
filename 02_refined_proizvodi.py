# Databricks notebook source
# MAGIC %sql
# MAGIC -- ciscenje proizvoda
# MAGIC CREATE TABLE IF NOT EXISTS workspace.projekat_refined.proizvodi AS
# MAGIC SELECT DISTINCT
# MAGIC  product_id, 
# MAGIC  name AS naziv,
# MAGIC  category AS kategorija,
# MAGIC  CAST(price AS DOUBLE) AS cena 
# MAGIC FROM workspace.projekat_raw.proizvodi;
# MAGIC
# MAGIC MERGE INTO workspace.projekat_refined.proizvodi AS t 
# MAGIC USING (
# MAGIC     SELECT DISTINCT
# MAGIC         product_id, 
# MAGIC         name AS naziv,
# MAGIC         category AS kategorija,
# MAGIC         CAST(price AS DOUBLE) AS cena 
# MAGIC FROM workspace.projekat_raw.proizvodi
# MAGIC ) AS s ON t.product_id = s.product_id
# MAGIC WHEN MATCHED THEN UPDATE SET * 
# MAGIC WHEN NOT MATCHED THEN INSERT *;
