# Databricks validation test for Silver layer data

from pyspark.sql.functions import col

orders_df = spark.read.parquet("/Volumes/workspace/default/raw_data/silver/orders")

null_order_ids = orders_df.filter(col("order_id").isNull()).count()
negative_quantity = orders_df.filter(col("quantity") < 0).count()

print(f"Null order IDs: {null_order_ids}")
print(f"Negative quantity rows: {negative_quantity}")

assert null_order_ids == 0, "order_id contains null values"
assert negative_quantity == 0, "quantity contains negative values"

print("Data quality checks passed successfully.")