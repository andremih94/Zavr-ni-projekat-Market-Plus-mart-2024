# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "6"
# ///
# MAGIC %sql
# MAGIC CREATE TABLE IF NOT EXISTS workspace.projekat_refined.prodaja (
# MAGIC     racun_id STRING,
# MAGIC     vreme STRING,
# MAGIC     datum DATE,
# MAGIC     customer_id STRING,
# MAGIC     prodavnica STRING,
# MAGIC     product_id STRING,
# MAGIC     kolicina INT,
# MAGIC     cena DOUBLE,
# MAGIC     iznos DOUBLE
# MAGIC );

# COMMAND ----------

# MAGIC %sql
# MAGIC MERGE INTO workspace.projekat_refined.prodaja AS t
# MAGIC USING (
# MAGIC     SELECT DISTINCT
# MAGIC         order_id AS racun_id,
# MAGIC         DATE_FORMAT(created_at, 'HH:mm:ss') AS vreme,
# MAGIC         CAST(created_at AS DATE) AS datum,
# MAGIC         customer_id,
# MAGIC         store AS prodavnica,
# MAGIC         product_id,
# MAGIC         CAST(qty AS INT) AS kolicina,
# MAGIC         CAST(unit_price AS DOUBLE) AS cena,
# MAGIC         ROUND(CAST(qty AS INT) * CAST(unit_price AS DOUBLE), 2) AS iznos
# MAGIC     FROM workspace.projekat_raw.prodaja
# MAGIC     WHERE izvorni_fajl = (SELECT MAX(izvorni_fajl) FROM workspace.projekat_raw.prodaja)
# MAGIC ) AS s
# MAGIC ON t.racun_id = s.racun_id AND t.product_id = s.product_id
# MAGIC WHEN MATCHED THEN UPDATE SET *
# MAGIC WHEN NOT MATCHED THEN INSERT *;
