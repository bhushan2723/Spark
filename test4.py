from pyspark.sql import SparkSession
from pyspark.sql.functions import col

spark = SparkSession.builder \
    .appName("Basic Data Processing") \
    .getOrCreate()

spark.sparkContext.setLogLevel("ERROR")

data = [
    (1, "Bhushan", 22, "IT", 30000),
    (2, "Amit", 25, "HR", 35000),
    (3, "Rahul", 30, "IT", 40000),
    (4, "Sneha", 28, "Finance", 45000),
    (5, "Neha", 26, "HR", 38000),
    (6, "Ravi", 32, "Finance", 50000)
]

columns = ["id", "name", "age", "department", "salary"]

df = spark.createDataFrame(data, columns)

print("=== Original Data ===")
df.show()

print("=== Schema ===")
df.printSchema()

print("=== Age > 25 ===")
df.filter(col("age") > 25).show()

print("=== Name and Salary ===")
df.select("name", "salary").show()

print("=== Sorted by Salary Desc ===")
df.orderBy(col("salary").desc()).show()

print("=== Group By Department ===")
df.groupBy("department").agg(
    {"*": "count", "salary": "avg"}
).show()

df_bonus = df.withColumn("bonus", col("salary") * 0.10)

print("=== With Bonus Column ===")
df_bonus.show()

df_renamed = df_bonus.withColumnRenamed("name", "employee_name")

print("=== Renamed Column ===")
df_renamed.show()

df_renamed.toPandas().to_csv("output.csv", index=False)

print("Data saved to CSV successfully!")

df_read = spark.read.csv("output.csv", header=True, inferSchema=True)

print("=== Read From CSV ===")
df_read.show()

spark.stop()

print("Spark session stopped.")