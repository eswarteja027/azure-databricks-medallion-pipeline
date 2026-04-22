from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("BronzeLayer").getOrCreate()

customers_df = spark.read.option("header", True).csv("data/raw/customers.csv")
products_df = spark.read.option("header", True).csv("data/raw/products.csv")
orders_df = spark.read.option("header", True).csv("data/raw/orders.csv")

customers_df.write.mode("overwrite").parquet("data/bronze/customers")
products_df.write.mode("overwrite").parquet("data/bronze/products")
orders_df.write.mode("overwrite").parquet("data/bronze/orders")

print("Bronze layer created successfully.")