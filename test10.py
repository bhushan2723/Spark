from pyspark.sql import SparkSession
from pyspark.sql.window import Window
from pyspark.sql.functions import row_number

spark = SparkSession.builder \
    .appName("WindowFunctionExample") \
    .getOrCreate()

data = [
    (1, "IT", 50000),
    (2, "IT", 60000),
    (3, "IT", 55000),
    (4, "HR", 45000)
]

df = spark.createDataFrame(
    data,
    ["emp_id", "dept", "salary"]
)

window_spec = Window.partitionBy("dept").orderBy(
    df.salary.desc()
)

result = df.withColumn(
    "rank",
    row_number().over(window_spec)
)

result.show()