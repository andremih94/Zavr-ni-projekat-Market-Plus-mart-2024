# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "6"
# ///
from pyspark.sql import functions as F

FACT_IME = 'workspace.projekat_modeled.fact_prodaja'
fact = spark.table(FACT_IME)
dim_proizvod = spark.table('workspace.projekat_modeled.dim_proizvod')
dim_prodavnica = spark.table('workspace.projekat_modeled.dim_prodavnica')
dim_datum = spark.table('workspace.projekat_modeled.dim_datum')

# COMMAND ----------

# A. Koliki je prihod svake prodavnice?

prihod_po_prodavnici = (
    fact.groupBy('prodavnica_id')
    .agg(F.sum('iznos').alias('prihod'))
    .join(dim_prodavnica, 'prodavnica_id')
    .orderBy(F.col('prihod').desc())
)
display(prihod_po_prodavnici)

# COMMAND ----------

# B. Koliko računa je veće od 10.000 dinara?

broj_velikih = (
    fact.groupBy('racun_id')
    .agg(F.sum('iznos').alias('ukupno'))
    .filter(F.col('ukupno') > 10000)
    .count()
)
print('Računa preko 10.000:', broj_velikih)

# COMMAND ----------

# C. Koliki je prihod svake kategorije i koliki je njen udeo u ukupnom prihodu?

po_kategoriji = (
    fact.join(dim_proizvod, 'product_id', 'left')
    .fillna({'kategorija': 'nepoznato'})
    .groupBy('kategorija')
    .agg(F.sum('iznos').alias('prihod'))
    .withColumn('udeo', F.round(F.expr(f'prihod / (SELECT SUM(iznos) FROM {FACT_IME}) * 100'), 2))
    .orderBy(F.col('prihod').desc())
)
display(po_kategoriji)

# COMMAND ----------

# D. Koji proizvod je svakog dana prodat u najviše komada?

komada = fact.groupBy('datum_key', 'product_id').agg(F.sum('kolicina').alias('komada'))
maks = komada.groupBy('datum_key').agg(F.max('komada').alias('komada'))

najprodavaniji = (
    komada.join(maks, ['datum_key', 'komada'])
    .groupBy('datum_key', 'komada')
    .agg(F.min('product_id').alias('product_id'))
    .join(dim_datum.select('datum_key', 'datum'), 'datum_key')
    .join(dim_proizvod.select('product_id', 'naziv'), 'product_id')
    .select('datum', 'naziv', 'komada')
    .orderBy('datum')
)
display(najprodavaniji)

# COMMAND ----------

# E. Koliki je prosečan račun kupaca sa karticom, a koliki bez kartice? Gde je prosečan račun najveći?

sa_karticom = fact.filter(F.col('customer_id').isNotNull()).withColumn('tip', F.lit('sa karticom'))
bez_kartice = fact.filter(F.col('customer_id').isNull()).withColumn('tip', F.lit('bez kartice'))

racuni = (
    sa_karticom.unionByName(bez_kartice)
    .groupBy('racun_id', 'prodavnica_id', 'tip')
    .agg(F.sum('iznos').alias('ukupno'))
)

display(
    racuni.groupBy('tip')
    .agg(F.count('*').alias('racuna'), F.round(F.avg('ukupno'), 2).alias('prosecan_racun'))
)

najveci = (
    racuni.groupBy('prodavnica_id', 'tip')
    .agg(F.avg('ukupno').alias('prosek'))
    .join(dim_prodavnica, 'prodavnica_id')
    .orderBy(F.col('prosek').desc())
    .first()
)
print(f'Najveći prosečan račun: {najveci.naziv} {najveci.tip} {round(najveci.prosek, 2)}')
