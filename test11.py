from pyspark.sql import SparkSession
from pyspark.sql.functions import broadcast

spark = SparkSession.builder \
    .appName("BroadcastJoinExample") \
    .getOrCreate()

large_data = [
    (1, 101),
    (2, 102),
    (3, 101)
]

small_data = [
    (101, "IT"),
    (102, "HR")
]

large_df = spark.createDataFrame(
    large_data,
    ["emp_id", "dept_id"]
)

small_df = spark.createDataFrame(
    small_data,
    ["dept_id", "dept_name"]
)

result = large_df.join(
    broadcast(small_df),
    "dept_id"
)

result.show()