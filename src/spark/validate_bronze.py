from pyspark.sql import SparkSession

spark = (
    SparkSession.builder
    .appName("AdventureWorks-Bronze-Validation")
    .master("local[*]")
    .getOrCreate()
)

file_path = "data/bronze/FactInternetSales.parquet"

bronze_df = spark.read.parquet(file_path)

print("Bronze Schema:")
bronze_df.printSchema()

print("First 10 records:")
bronze_df.show(10, truncate=False)

print("Bronze row count:", bronze_df.count())

spark.stop()