from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("Read Write Files Practice") \
    .getOrCreate()

spark.sparkContext.setLogLevel("ERROR")

data = [
    (1, "Bhushan", 22, "IT", 30000),
    (2, "Amit", 25, "HR", 35000),
    (3, "Rahul", 30, "IT", 40000),
    (4, "Sneha", 28, "Finance", 45000)
]

columns = ["id", "name", "age", "department", "salary"]

df = spark.createDataFrame(data, columns)

print("=== Original Data ===")
df.show()

df.toPandas().to_csv("employees.csv", index=False)
print("CSV file saved successfully")

df_read_csv = spark.read.csv("employees.csv", header=True, inferSchema=True)

print("=== Read CSV ===")
df_read_csv.show()

df.toPandas().to_json("employees.json", orient="records")
print("JSON file saved successfully")

df_read_json = spark.read.json("employees.json")

print("=== Read JSON ===")
df_read_json.show()

df.write.mode("overwrite").parquet("employees_parquet")

df_read_parquet = spark.read.parquet("employees_parquet")

print("=== Read Parquet ===")
df_read_parquet.show()

spark.stop()