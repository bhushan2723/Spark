from pyspark.sql import SparkSession

spark = SparkSession.builder.getOrCreate()

data = [("A", 10), ("B", 20)]

df = spark.createDataFrame(data, ["Name", "Marks"])

df.show()

spark.stop()