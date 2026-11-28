from pyspark.sql import SparkSession
from pyspark.sql.functions import sum, countDistinct, round

spark = (
    SparkSession.builder
    .appName("AdventureWorks-Silver-to-Gold")
    .master("local[*]")
    .getOrCreate()
)

silver_path = "data/silver/fact_internet_sales"
gold_path = "data/gold/sales_by_territory"

df = spark.read.parquet(silver_path)

print("Silver row count:", df.count())

gold_df = (
    df.groupBy("SalesTerritoryKey")
    .agg(
        countDistinct("SalesOrderNumber").alias("total_orders"),
        sum("OrderQuantity").alias("total_quantity_sold"),
        round(sum("SalesAmount"), 2).alias("total_sales_revenue"),
        round(sum("TotalProductCost"), 2).alias("total_product_cost")
    )
)

gold_df.write.mode("overwrite").parquet(gold_path)

print("Gold data:")
gold_df.orderBy("SalesTerritoryKey").show(truncate=False)

print("Gold row count:", gold_df.count())
print("Gold data saved successfully!")

spark.stop()