# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "6"
# dependencies = [
#   "phonenumbers",
# ]
# ///
# MAGIC %pip install phonenumbers

# COMMAND ----------

# MAGIC %restart_python

# COMMAND ----------

import phonenumbers

def ocisti_telefon(broj):
    if broj is None:
        return None
    try:
        parsed = phonenumbers.parse(broj, 'RS')
        if phonenumbers.is_valid_number(parsed):
            return phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.E164)
        return None
    except Exception:
        return None
    
spark.udf.register('ocisti_telefon', ocisti_telefon, 'string')

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE SCHEMA IF NOT EXISTS workspace.projekat_refined;
# MAGIC
# MAGIC CREATE TABLE IF NOT EXISTS workspace.projekat_refined.kupci (
# MAGIC     customer_id STRING,
# MAGIC     ime STRING,
# MAGIC     email STRING,
# MAGIC     telefon STRING,
# MAGIC     grad STRING
# MAGIC );

# COMMAND ----------

# MAGIC %sql
# MAGIC MERGE INTO workspace.projekat_refined.kupci AS t
# MAGIC USING (
# MAGIC     SELECT DISTINCT
# MAGIC         customer_id,
# MAGIC         name AS ime,
# MAGIC         email,
# MAGIC         ocisti_telefon(phone) AS telefon,
# MAGIC         city AS grad
# MAGIC     FROM workspace.projekat_raw.kupci
# MAGIC     WHERE izvorni_fajl = (SELECT MAX(izvorni_fajl) FROM workspace.projekat_raw.kupci)
# MAGIC ) AS s
# MAGIC ON t.customer_id = s.customer_id
# MAGIC WHEN MATCHED THEN UPDATE SET *
# MAGIC WHEN NOT MATCHED THEN INSERT *;
