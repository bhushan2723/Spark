from pyspark.sql import SparkSession

# 1. Start Spark Session
spark = SparkSession.builder \
    .appName("Basic PySpark App") \
    .getOrCreate()

# 2. Reduce logs (optional)
spark.sparkContext.setLogLevel("ERROR")

# 3. Create sample data
data = [
    ("Bhushan", 22, "Pune"),
    ("Amit", 25, "Mumbai"),
    ("Rahul", 30, "Delhi"),
    ("Sneha", 28, "Pune")
]

# 4. Create DataFrame with column names
columns = ["Name", "Age", "City"]
df = spark.createDataFrame(data, columns)

# 5. Show original data
print("\n=== Original Data ===")
df.show()

# 6. Filter data (Age > 25)
print("\n=== Filtered Data (Age > 25) ===")
filtered_df = df.filter(df.Age > 25)
filtered_df.show()

# 7. Group by City and count
print("\n=== Group By City ===")
grouped_df = df.groupBy("City").count()
grouped_df.show()

# 8. Stop Spark Session
spark.stop()