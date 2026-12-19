# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "6"
# ///
# MAGIC %sql
# MAGIC CREATE TABLE IF NOT EXISTS workspace.projekat_raw.prodaja AS
# MAGIC SELECT *, _metadata.file_name AS izvorni_fajl
# MAGIC FROM read_files('/Volumes/workspace/projekat_raw/fajlovi/prodaja/',
# MAGIC   format => 'csv', header => true, inferColumnTypes => false)
# MAGIC LIMIT 0;
# MAGIC
# MAGIC CREATE TABLE IF NOT EXISTS workspace.projekat_raw.kupci AS
# MAGIC SELECT *, _metadata.file_name AS izvorni_fajl
# MAGIC FROM read_files('/Volumes/workspace/projekat_raw/fajlovi/kupci/',
# MAGIC   format => 'csv', header => true, inferColumnTypes => false)
# MAGIC LIMIT 0;
# MAGIC
# MAGIC CREATE TABLE IF NOT EXISTS workspace.projekat_raw.proizvodi AS
# MAGIC SELECT *, _metadata.file_name AS izvorni_fajl
# MAGIC FROM read_files('/Volumes/workspace/projekat_raw/fajlovi/proizvodi/',
# MAGIC   format => 'csv', header => true, inferColumnTypes => false)
# MAGIC LIMIT 0;

# COMMAND ----------

prethodni = spark.sql('SELECT MAX(izvorni_fajl) FROM workspace.projekat_raw.prodaja').collect()[0][0]

# COMMAND ----------

# MAGIC %sql
# MAGIC INSERT INTO workspace.projekat_raw.prodaja
# MAGIC WITH svi AS (
# MAGIC     SELECT *, _metadata.file_name AS izvorni_fajl
# MAGIC     FROM read_files('/Volumes/workspace/projekat_raw/fajlovi/prodaja/',
# MAGIC       format => 'csv', header => true, inferColumnTypes => false)
# MAGIC )
# MAGIC SELECT * FROM svi
# MAGIC WHERE izvorni_fajl = (
# MAGIC     SELECT MIN(izvorni_fajl) FROM svi
# MAGIC     WHERE izvorni_fajl NOT IN (SELECT izvorni_fajl FROM workspace.projekat_raw.prodaja)
# MAGIC );

# COMMAND ----------

# MAGIC %sql
# MAGIC INSERT INTO workspace.projekat_raw.kupci
# MAGIC WITH svi AS (
# MAGIC     SELECT *, _metadata.file_name AS izvorni_fajl
# MAGIC     FROM read_files('/Volumes/workspace/projekat_raw/fajlovi/kupci/',
# MAGIC       format => 'csv', header => true, inferColumnTypes => false)
# MAGIC )
# MAGIC SELECT * FROM svi
# MAGIC WHERE izvorni_fajl = (
# MAGIC     SELECT MIN(izvorni_fajl) FROM svi
# MAGIC     WHERE izvorni_fajl NOT IN (SELECT izvorni_fajl FROM workspace.projekat_raw.kupci)
# MAGIC );

# COMMAND ----------

# MAGIC %sql
# MAGIC INSERT INTO workspace.projekat_raw.proizvodi
# MAGIC WITH svi AS (
# MAGIC     SELECT *, _metadata.file_name AS izvorni_fajl
# MAGIC     FROM read_files('/Volumes/workspace/projekat_raw/fajlovi/proizvodi/',
# MAGIC       format => 'csv', header => true, inferColumnTypes => false)
# MAGIC )
# MAGIC SELECT * FROM svi
# MAGIC WHERE izvorni_fajl = (
# MAGIC     SELECT MIN(izvorni_fajl) FROM svi
# MAGIC     WHERE izvorni_fajl NOT IN (SELECT izvorni_fajl FROM workspace.projekat_raw.proizvodi)
# MAGIC );

# COMMAND ----------

novi = spark.sql('SELECT MAX(izvorni_fajl) FROM workspace.projekat_raw.prodaja').collect()[0][0]

if novi == prethodni:
    print('Nema novih podataka.')
else:
    print('Ucitan dan: ' + novi)
