from pyspark.sql import SparkSession
from pyspark.sql.functions import col, when, trim, length, count

spark = (
    SparkSession.builder
    .appName("AdventureWorks-Data-Cleaning")
    .master("local[*]")
    .getOrCreate()
)

df = spark.read.parquet(
    "data/processed/FactInternetSales.parquet"
)

print("Original row count:", df.count())

cleaned_df = df.dropDuplicates()

print("Rows after removing duplicates:", cleaned_df.count())

cleaned_df = cleaned_df.filter(
    col("SalesAmount").isNotNull()
)

print("Rows after removing NULL SalesAmount:", cleaned_df.count())

columns_to_clean = [
    "CarrierTrackingNumber",
    "CustomerPONumber"
]

for column_name in columns_to_clean:
    cleaned_df = cleaned_df.withColumn(
        column_name,
        when(
            length(trim(col(column_name))) == 0,
            None
        ).otherwise(col(column_name))
    )

cleaned_df.select(
    "SalesOrderNumber",
    "CarrierTrackingNumber",
    "CustomerPONumber"
).show(10, truncate=False)

output_path = "data/silver/fact_internet_sales"

cleaned_df.write \
    .mode("overwrite") \
    .parquet(output_path)

print("Silver data saved successfully!")

silver_df = spark.read.parquet(output_path)

print("Silver row count:", silver_df.count())

silver_df.select(
    count(when(col("CarrierTrackingNumber").isNull(), 1))
        .alias("tracking_nulls"),
    count(when(trim(col("CarrierTrackingNumber")) == "", 1))
        .alias("tracking_empty"),
    count(when(col("CustomerPONumber").isNull(), 1))
        .alias("po_nulls"),
    count(when(trim(col("CustomerPONumber")) == "", 1))
        .alias("po_empty")
).show()

spark.stop()