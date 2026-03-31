from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("RepartitionExample") \
    .getOrCreate()

data = [(i, f"name{i}") for i in range(10)]

df = spark.createDataFrame(data, ["id", "name"])

new_df = df.repartition(4)

print(new_df.rdd.getNumPartitions())