# Architecture Overview

This project demonstrates a medallion-style data engineering pipeline built in Databricks for e-commerce data processing.

## Layers

### Bronze
Raw source files are ingested without major transformation.

**Input files**
- customers.csv
- products.csv
- orders.csv

**Purpose**
- preserve raw source data
- create a landing zone for downstream processing

### Silver
Bronze data is cleaned and standardized.

**Transformations**
- removed duplicates
- converted date fields into proper date format
- cast numeric fields into correct data types
- derived `total_amount = quantity * unit_price`

**Purpose**
- improve data quality
- prepare structured datasets for analytics

### Gold
Silver data is aggregated into business-ready datasets.

**Outputs**
- customer_order_summary
- product_sales_summary
- daily_sales_summary

**Purpose**
- support reporting and KPI analysis
- provide curated datasets for business users

## End-to-End Flow

Raw CSV Files -> Bronze -> Silver -> Gold

## Technologies Used
- Databricks
- PySpark
- Python
- SQL
- Parquet
- Medallion Architecture