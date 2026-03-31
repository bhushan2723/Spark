from pyspark.sql import SparkSession

spark = SparkSession.builder.getOrCreate()

df = spark.read.csv("data.csv", header=True, inferSchema=True)

df.show()