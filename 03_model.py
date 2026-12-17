# Databricks notebook source
# MAGIC %sql
# MAGIC CREATE SCHEMA IF NOT EXISTS workspace.projekat_modeled;
# MAGIC
# MAGIC CREATE OR REPLACE TABLE workspace.projekat_modeled.dim_kupac AS 
# MAGIC SELECT customer_id, ime, email, telefon, grad
# MAGIC FROM workspace.projekat_refined.kupci;
# MAGIC
# MAGIC CREATE OR REPLACE TABLE workspace.projekat_modeled.dim_proizvod AS 
# MAGIC SELECT product_id, naziv, kategorija
# MAGIC FROM workspace.projekat_refined.proizvodi;
# MAGIC
# MAGIC CREATE OR REPLACE TABLE workspace.projekat_modeled.dim_prodavnica AS 
# MAGIC SELECT row_number() OVER (ORDER BY prodavnica) AS prodavnica_id,
# MAGIC prodavnica AS naziv
# MAGIC FROM workspace.projekat_refined.prodaja;
# MAGIC
# MAGIC CREATE OR REPLACE TABLE workspace.projekat_modeled.dim_datum AS 
# MAGIC SELECT CAST(DATE_FORMAT(datum, 'yyyyMMdd') AS INT) AS datum_key,
# MAGIC        datum,
# MAGIC        YEAR(datum) AS godina,
# MAGIC        MONTH(datum) AS mesec,
# MAGIC        DAY(datum) AS dan
# MAGIC FROM workspace.projekat_refined.prodaja;
# MAGIC
# MAGIC CREATE OR REPLACE TABLE workspace.projekat_modeled.fact_prodaja AS 
# MAGIC SELECT
# MAGIC     p.racun_id,
# MAGIC     CAST(DATE_FORMAT(p.datum, 'yyyyMMdd') AS INT) AS datum_key,
# MAGIC     p.vreme,
# MAGIC     p.customer_id,
# MAGIC     p.product_id,
# MAGIC     s.prodavnica_id,
# MAGIC     p.kolicina,
# MAGIC     p.cena,
# MAGIC     p.iznos
# MAGIC FROM workspace.projekat_refined.prodaja AS p
# MAGIC JOIN workspace.projekat_modeled.dim_prodavnica AS s
# MAGIC ON p.prodavnica = s.naziv;

# COMMAND ----------


