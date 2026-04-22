# Databricks notebook source

# COMMAND ----------
# Read raw files from volume
customers_df = spark.read.option("header", True).csv("/Volumes/workspace/default/raw_data/customers.csv")
products_df = spark.read.option("header", True).csv("/Volumes/workspace/default/raw_data/products.csv")
orders_df = spark.read.option("header", True).csv("/Volumes/workspace/default/raw_data/orders.csv")

display(customers_df)

# COMMAND ----------
# Bronze layer
customers_df.write.mode("overwrite").parquet("/Volumes/workspace/default/raw_data/bronze/customers")
products_df.write.mode("overwrite").parquet("/Volumes/workspace/default/raw_data/bronze/products")
orders_df.write.mode("overwrite").parquet("/Volumes/workspace/default/raw_data/bronze/orders")

print("Bronze layer created successfully.")

# COMMAND ----------
# Silver layer
from pyspark.sql.functions import col, to_date, expr

customers_bronze = spark.read.parquet("/Volumes/workspace/default/raw_data/bronze/customers")
products_bronze = spark.read.parquet("/Volumes/workspace/default/raw_data/bronze/products")
orders_bronze = spark.read.parquet("/Volumes/workspace/default/raw_data/bronze/orders")

customers_silver = customers_bronze.dropDuplicates(["customer_id"]) \
    .withColumn("signup_date", to_date(col("signup_date"), "yyyy-MM-dd"))

products_silver = products_bronze.dropDuplicates(["product_id"]) \
    .withColumn("price", col("price").cast("double"))

orders_silver = orders_bronze.dropDuplicates(["order_id"]) \
    .withColumn("order_date", to_date(col("order_date"), "yyyy-MM-dd")) \
    .withColumn("quantity", col("quantity").cast("int")) \
    .withColumn("unit_price", col("unit_price").cast("double")) \
    .withColumn("total_amount", expr("quantity * unit_price"))

customers_silver.write.mode("overwrite").parquet("/Volumes/workspace/default/raw_data/silver/customers")
products_silver.write.mode("overwrite").parquet("/Volumes/workspace/default/raw_data/silver/products")
orders_silver.write.mode("overwrite").parquet("/Volumes/workspace/default/raw_data/silver/orders")

print("Silver layer created successfully.")

# COMMAND ----------
# Gold layer
from pyspark.sql.functions import sum, count

orders_silver = spark.read.parquet("/Volumes/workspace/default/raw_data/silver/orders")

customer_order_summary = orders_silver.groupBy("customer_id").agg(
    count("order_id").alias("total_orders"),
    sum("total_amount").alias("total_spent")
)

product_sales_summary = orders_silver.groupBy("product_id").agg(
    sum("quantity").alias("total_quantity_sold"),
    sum("total_amount").alias("total_revenue")
)

daily_sales_summary = orders_silver.groupBy("order_date").agg(
    sum("total_amount").alias("daily_revenue")
)

customer_order_summary.write.mode("overwrite").parquet("/Volumes/workspace/default/raw_data/gold/customer_order_summary")
product_sales_summary.write.mode("overwrite").parquet("/Volumes/workspace/default/raw_data/gold/product_sales_summary")
daily_sales_summary.write.mode("overwrite").parquet("/Volumes/workspace/default/raw_data/gold/daily_sales_summary")

print("Gold layer created successfully.")

# COMMAND ----------
# Verify gold output
gold_customer_summary = spark.read.parquet("/Volumes/workspace/default/raw_data/gold/customer_order_summary")
display(gold_customer_summary)