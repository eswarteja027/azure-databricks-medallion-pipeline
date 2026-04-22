from pyspark.sql import SparkSession
from pyspark.sql.functions import sum, count

spark = SparkSession.builder.appName("GoldLayer").getOrCreate()

orders_df = spark.read.parquet("data/silver/orders")

customer_order_summary = orders_df.groupBy("customer_id").agg(
    count("order_id").alias("total_orders"),
    sum("total_amount").alias("total_spent")
)

product_sales_summary = orders_df.groupBy("product_id").agg(
    sum("quantity").alias("total_quantity_sold"),
    sum("total_amount").alias("total_revenue")
)

daily_sales_summary = orders_df.groupBy("order_date").agg(
    sum("total_amount").alias("daily_revenue")
)

customer_order_summary.write.mode("overwrite").parquet("data/gold/customer_order_summary")
product_sales_summary.write.mode("overwrite").parquet("data/gold/product_sales_summary")
daily_sales_summary.write.mode("overwrite").parquet("data/gold/daily_sales_summary")

print("Gold layer created successfully.")