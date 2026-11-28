from pyspark.sql import SparkSession
from pyspark.sql.functions import col, when, trim, length

spark = (
    SparkSession.builder
    .appName("AdventureWorks-Bronze-to-Silver")
    .master("local[*]")
    .getOrCreate()
)

bronze_path = "data/bronze/FactInternetSales.parquet"
silver_path = "data/silver/fact_internet_sales"

df = spark.read.parquet(bronze_path)

print("Bronze row count:", df.count())

cleaned_df = df.dropDuplicates()

cleaned_df = cleaned_df.filter(
    col("SalesAmount").isNotNull()
)

for column_name in ["CarrierTrackingNumber", "CustomerPONumber"]:
    cleaned_df = cleaned_df.withColumn(
        column_name,
        when(
            length(trim(col(column_name))) == 0,
            None
        ).otherwise(col(column_name))
    )

cleaned_df.write.mode("overwrite").parquet(silver_path)

print("Silver row count:", cleaned_df.count())
print("Silver data saved successfully!")

spark.stop()