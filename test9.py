from pyspark.sql import SparkSession
from pyspark.sql.functions import avg, sum

spark = SparkSession.builder \
    .appName("GroupByExample") \
    .getOrCreate()

data = [
    (1, "IT", 50000),
    (2, "IT", 60000),
    (3, "HR", 40000)
]

df = spark.createDataFrame(
    data,
    ["id", "dept", "salary"]
)

result = df.groupBy("dept").agg(
    avg("salary").alias("avg_salary"),
    sum("salary").alias("total_salary")
)

result.show()