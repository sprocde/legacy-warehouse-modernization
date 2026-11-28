from pyspark.sql import SparkSession
from pyspark.sql.functions import sum, count

spark = (
    SparkSession.builder
    .appName("AdventureWorks-Gold-Validation")
    .master("local[*]")
    .getOrCreate()
)

silver_path = "data/silver/fact_internet_sales"
gold_path = "data/gold/sales_by_territory"

silver_df = spark.read.parquet(silver_path)
gold_df = spark.read.parquet(gold_path)

print("SILVER LAYER")
print("Silver rows:", silver_df.count())

silver_df.select(
    sum("OrderQuantity").alias("total_quantity"),
    sum("SalesAmount").alias("total_revenue"),
    sum("TotalProductCost").alias("total_cost")
).show()

print("GOLD LAYER")
print("Gold rows:", gold_df.count())

gold_df.orderBy("SalesTerritoryKey").show(truncate=False)

gold_df.select(
    sum("total_quantity_sold").alias("total_quantity"),
    sum("total_sales_revenue").alias("total_revenue"),
    sum("total_product_cost").alias("total_cost")
).show()

spark.stop()