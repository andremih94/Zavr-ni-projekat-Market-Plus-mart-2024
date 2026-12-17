# Databricks notebook source
# MAGIC %sql
# MAGIC OPTIMIZE workspace.projekat_raw.kupci;
# MAGIC OPTIMIZE workspace.projekat_raw.prodaja;
# MAGIC OPTIMIZE workspace.projekat_raw.proizvodi;
# MAGIC
# MAGIC OPTIMIZE workspace.projekat_refined.kupci;
# MAGIC OPTIMIZE workspace.projekat_refined.prodaja;
# MAGIC OPTIMIZE workspace.projekat_refined.proizvodi;
# MAGIC
# MAGIC OPTIMIZE workspace.projekat_modeled.dim_datum;
# MAGIC OPTIMIZE workspace.projekat_modeled.dim_kupac;
# MAGIC OPTIMIZE workspace.projekat_modeled.dim_prodavnica;
# MAGIC OPTIMIZE workspace.projekat_modeled.dim_proizvod;
# MAGIC OPTIMIZE workspace.projekat_modeled.fact_prodaja;
# MAGIC
# MAGIC VACUUM workspace.projekat_raw.kupci;
# MAGIC VACUUM workspace.projekat_raw.prodaja;
# MAGIC VACUUM workspace.projekat_raw.proizvodi;
# MAGIC
# MAGIC VACUUM workspace.projekat_refined.kupci;
# MAGIC VACUUM workspace.projekat_refined.prodaja;
# MAGIC VACUUM workspace.projekat_refined.proizvodi;
# MAGIC
# MAGIC VACUUM workspace.projekat_modeled.dim_datum;
# MAGIC VACUUM workspace.projekat_modeled.dim_kupac;
# MAGIC VACUUM workspace.projekat_modeled.dim_prodavnica;
# MAGIC VACUUM workspace.projekat_modeled.dim_proizvod;
# MAGIC VACUUM workspace.projekat_modeled.fact_prodaja;
