from pyspark.sql import SparkSession
import time

spark = SparkSession.builder \
    .appName("CSV UI Demo") \
    .getOrCreate()

spark.sparkContext.setLogLevel("ERROR")

# Read local CSV file
df = spark.read.csv(
    "C:/Users/bhush/Downloads/emp.csv",
    header=True,
    inferSchema=True
)

print("=== First 10 Rows ===")
df.show(10)

print("=== Total Rows ===")
print(df.count())

print("=== Department-wise Count ===")
df.groupBy("department").count().show()

print("Open Spark UI in browser: http://localhost:4040")

# Keep Spark alive for UI
time.sleep(600)