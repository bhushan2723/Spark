from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("Parquet Test") \
    .getOrCreate()

data = [
    (1, "Bhushan", 30000),
    (2, "Rahul", 40000)
]

df = spark.createDataFrame(data, ["id", "name", "salary"])

df.write.mode("overwrite").parquet("employees_parquet")

df_read = spark.read.parquet("employees_parquet")

df_read.show()

spark.stop()