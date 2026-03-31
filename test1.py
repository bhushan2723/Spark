from pyspark.sql import SparkSession

# start spark
spark = SparkSession.builder.getOrCreate()

# read CSV file
df = spark.read.csv("data1.csv", header=True, inferSchema=True)

# show full data
print("Original Data:")
df.show()

# filter people age > 25
print("Filtered Data (Age > 25):")
df.filter(df.Age > 25).show()

# group by city and count
print("Group By City:")
df.groupBy("City").count().show()