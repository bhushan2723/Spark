from pyspark.sql import SparkSession


spark = SparkSession.builder \
    .appName("RightJoinExample") \
    .getOrCreate()


employees_data = [
    (1, "Bhushan", 101, 50000),
    (2, "Rahul", 102, 60000),
    (3, "Amit", 101, 55000)
]

departments_data = [
    (101, "IT"),
    (102, "HR"),
    (103, "Finance")
]

employees = spark.createDataFrame(
    employees_data,
    ["emp_id", "name", "dept_id", "salary"]
)

departments = spark.createDataFrame(
    departments_data,
    ["dept_id", "dept_name"]
)

result = employees.join(
    departments,
    "dept_id",
    "right"
)

result.show()