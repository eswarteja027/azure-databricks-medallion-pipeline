from pyspark.sql import SparkSession
from pyspark.sql.functions import col, to_date, expr

spark = SparkSession.builder.appName("SilverLayer").getOrCreate()

customers_df = spark.read.parquet("data/bronze/customers")
products_df = spark.read.parquet("data/bronze/products")
orders_df = spark.read.parquet("data/bronze/orders")

customers_clean = customers_df.dropDuplicates(["customer_id"]) \
    .withColumn("signup_date", to_date(col("signup_date"), "yyyy-MM-dd"))

products_clean = products_df.dropDuplicates(["product_id"]) \
    .withColumn("price", col("price").cast("double"))

orders_clean = orders_df.dropDuplicates(["order_id"]) \
    .withColumn("order_date", to_date(col("order_date"), "yyyy-MM-dd")) \
    .withColumn("quantity", col("quantity").cast("int")) \
    .withColumn("unit_price", col("unit_price").cast("double")) \
    .withColumn("total_amount", expr("quantity * unit_price"))

customers_clean.write.mode("overwrite").parquet("data/silver/customers")
products_clean.write.mode("overwrite").parquet("data/silver/products")
orders_clean.write.mode("overwrite").parquet("data/silver/orders")

print("Silver layer created successfully.")