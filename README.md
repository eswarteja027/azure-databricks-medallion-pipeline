# Azure Databricks Medallion Pipeline

This project demonstrates an end-to-end data engineering pipeline built using a medallion architecture in Databricks. The pipeline processes e-commerce customer, product, and order data through Bronze, Silver, and Gold layers using PySpark.

## Tech Stack
- Azure Databricks / Databricks Community Edition
- PySpark
- Python
- SQL
- Parquet
- Medallion Architecture

## Project Overview
The project simulates a real-world e-commerce data engineering workflow.

### Bronze Layer
Raw CSV files are ingested as-is from source storage.

### Silver Layer
Data is cleaned, deduplicated, standardized, and transformed into structured datasets.

### Gold Layer
Business-ready aggregated datasets are created for analytics and reporting.

## Source Data
The project uses three input datasets:
- `customers.csv`
- `products.csv`
- `orders.csv`

## Project Structure
```text
azure-databricks-medallion-pipeline/
│
├── data/
│   └── raw/
│       ├── customers.csv
│       ├── products.csv
│       └── orders.csv
│
├── notebooks/
│   └── medallion_pipeline_databricks.py
│
├── src/
│   ├── bronze_layer.py
│   ├── silver_layer.py
│   └── gold_layer.py
│
├── sql/
├── docs/
├── tests/
├── requirements.txt
└── README.md
## Data Quality Validation
The project includes basic data quality checks on the Silver layer data.

### Validations performed
- null check on `order_id`
- negative value check on `quantity`

Validation logic is available in:
- `tests/test_data_quality.py`

## Sample Output
The following screenshot shows the Gold layer customer order summary generated in Databricks.

![Gold Output](docs/gold_output.png)

