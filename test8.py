from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("LeftJoinExample") \
    .getOrCreate()

employees_data = [
    (1, "Bhushan", 101),
    (2, "Rahul", 102),
    (3, "Amit", 103)
]

departments_data = [
    (101, "IT"),
    (102, "HR")
]

employees = spark.createDataFrame(
    employees_data,
    ["emp_id", "name", "dept_id"]
)

departments = spark.createDataFrame(
    departments_data,
    ["dept_id", "dept_name"]
)

result = employees.join(
    departments,
    "dept_id",
    "left"
)

result.show()