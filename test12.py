from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("CacheExample") \
    .getOrCreate()

data = [
    (1, "Bhushan", 50000),
    (2, "Rahul", 60000)
]

df = spark.createDataFrame(
    data,
    ["id", "name", "salary"]
)

df.cache()

df.show()
df.count()