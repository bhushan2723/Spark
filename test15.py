from pyspark.sql import SparkSession
from pyspark.sql.functions import col, upper, trim
import random
import time

# Create Spark Session
spark = SparkSession.builder \
    .appName("Spark UI Monitoring Demo") \
    .getOrCreate()

spark.sparkContext.setLogLevel("ERROR")

# Generate 1000 rows
departments = ["IT", "HR", "Finance", "Sales", "Marketing"]
names = ["Bhushan", "Amit", "Rahul", "Sneha", "Priya", "Neha", "Rohit"]

data = []

for i in range(1, 1001):
    row = (
        i,
        random.choice(names),
        random.randint(21, 40),
        random.choice(departments),
        random.randint(25000, 100000)
    )
    data.append(row)

columns = ["id", "name", "age", "department", "salary"]

df = spark.createDataFrame(data, columns)

# Trigger jobs
df.show(10)
df.count()

# Preprocessing
df_clean = df.dropDuplicates()

df_clean = df_clean.withColumn(
    "name",
    upper(trim(col("name")))
)

df_clean = df_clean.filter(
    col("salary") > 50000
)

# Trigger another Spark job
df_clean.groupBy("department").avg("salary").show()

print("Spark UI URL: http://localhost:4040")
print("Spark session is kept alive for 10 minutes...")
print("Open the above URL in browser now")

# Keep Spark alive
time.sleep(600)