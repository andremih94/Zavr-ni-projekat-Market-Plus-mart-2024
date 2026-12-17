# Databricks notebook source
# MAGIC %sql
# MAGIC CREATE OR REPLACE TABLE workspace.projekat_raw.prodaja AS
# MAGIC SELECT
# MAGIC   *,
# MAGIC   _metadata.file_name AS izvorni_fajl
# MAGIC FROM read_files(
# MAGIC   '/Volumes/workspace/projekat_raw/fajlovi/prodaja/',
# MAGIC   format => 'csv',
# MAGIC   header => true,
# MAGIC   inferColumnTypes => false
# MAGIC )
# MAGIC LIMIT 0;
# MAGIC
# MAGIC INSERT INTO workspace.projekat_raw.prodaja
# MAGIC WITH svi AS (
# MAGIC     SELECT *, _metadata.file_name AS izvorni_fajl
# MAGIC     FROM read_files('/Volumes/workspace/projekat_raw/fajlovi/prodaja/',
# MAGIC   format => 'csv',
# MAGIC   header => true,
# MAGIC   inferColumnTypes => false
# MAGIC   )
# MAGIC )
# MAGIC     SELECT * FROM svi
# MAGIC     WHERE izvorni_fajl = (SELECT MIN(izvorni_fajl) FROM svi
# MAGIC     WHERE izvorni_fajl NOT IN (SELECT izvorni_fajl FROM workspace.projekat_raw.prodaja
# MAGIC     )
# MAGIC );

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE OR REPLACE TABLE workspace.projekat_raw.kupci AS
# MAGIC SELECT
# MAGIC   *,
# MAGIC   _metadata.file_name AS izvorni_fajl
# MAGIC FROM read_files(
# MAGIC   '/Volumes/workspace/projekat_raw/fajlovi/kupci/',
# MAGIC   format => 'csv',
# MAGIC   header => true,
# MAGIC   inferColumnTypes => false
# MAGIC )
# MAGIC LIMIT 0;
# MAGIC
# MAGIC INSERT INTO workspace.projekat_raw.kupci
# MAGIC WITH svi AS (
# MAGIC     SELECT *, _metadata.file_name AS izvorni_fajl
# MAGIC     FROM read_files('/Volumes/workspace/projekat_raw/fajlovi/kupci/',
# MAGIC   format => 'csv',
# MAGIC   header => true,
# MAGIC   inferColumnTypes => false
# MAGIC   )
# MAGIC )
# MAGIC     SELECT * FROM svi
# MAGIC     WHERE izvorni_fajl = (SELECT MIN(izvorni_fajl) FROM svi
# MAGIC     WHERE izvorni_fajl NOT IN (SELECT izvorni_fajl FROM workspace.projekat_raw.kupci
# MAGIC     )
# MAGIC );

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE OR REPLACE TABLE workspace.projekat_raw.proizvodi AS
# MAGIC SELECT
# MAGIC   *,
# MAGIC   _metadata.file_name AS izvorni_fajl
# MAGIC FROM read_files(
# MAGIC   '/Volumes/workspace/projekat_raw/fajlovi/proizvodi/',
# MAGIC   format => 'csv',
# MAGIC   header => true,
# MAGIC   inferColumnTypes => false
# MAGIC )
# MAGIC LIMIT 0;
# MAGIC
# MAGIC INSERT INTO workspace.projekat_raw.proizvodi
# MAGIC WITH svi AS (
# MAGIC     SELECT *, _metadata.file_name AS izvorni_fajl
# MAGIC     FROM read_files('/Volumes/workspace/projekat_raw/fajlovi/proizvodi/',
# MAGIC   format => 'csv',
# MAGIC   header => true,
# MAGIC   inferColumnTypes => false
# MAGIC   )
# MAGIC )
# MAGIC     SELECT * FROM svi
# MAGIC     WHERE izvorni_fajl = (SELECT MIN(izvorni_fajl) FROM svi
# MAGIC     WHERE izvorni_fajl NOT IN (SELECT izvorni_fajl FROM workspace.projekat_raw.proizvodi
# MAGIC     )
# MAGIC );
