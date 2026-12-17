# Databricks notebook source
# MAGIC %sql
# MAGIC -- ciscenje prodaje
# MAGIC CREATE TABLE IF NOT EXISTS workspace.projekat_refined.prodaja AS
# MAGIC SELECT DISTINCT
# MAGIC   order_id AS racun_id,
# MAGIC   DATE_FORMAT(created_at, 'HH:mm:ss') AS vreme,
# MAGIC   CAST(created_at AS DATE) AS datum,
# MAGIC   customer_id,
# MAGIC   store AS prodavnica,
# MAGIC   product_id,
# MAGIC   CAST(qty AS INT) AS kolicina,
# MAGIC   CAST(unit_price AS DOUBLE) AS cena,
# MAGIC   ROUND(kolicina * cena, 2) AS iznos
# MAGIC FROM workspace.projekat_raw.prodaja;
# MAGIC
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
# MAGIC         ROUND(kolicina * cena, 2) AS iznos
# MAGIC         FROM workspace.projekat_raw.prodaja
# MAGIC         ) AS s ON t.racun_id = s.racun_id AND t.product_id = s.product_id
# MAGIC         WHEN MATCHED THEN UPDATE SET * 
# MAGIC         WHEN NOT MATCHED THEN INSERT *;
