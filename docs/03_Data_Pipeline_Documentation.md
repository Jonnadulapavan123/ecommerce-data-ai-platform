# ShopSphere – Data Pipeline Documentation

## 1. Introduction

The ShopSphere data pipeline is implemented using Databricks, PySpark, SQL, and Delta Lake.

It follows the Medallion Architecture to transform raw e-commerce data into clean, validated, and business-ready datasets.

The pipeline processes four datasets:

- Customers
- Orders
- Products
- Reviews

## 2. Source Datasets

| Dataset | Description |
|---|---|
| customers.csv | Customer information |
| orders.csv | Customer order transactions |
| products.csv | Product information |
| reviews.jsonl | Customer product reviews |

## 3. Bronze Layer – Raw Data Ingestion

**Purpose:** Store source data with minimal transformation.

Target tables:

| Table | Records |
|---|---:|
| workspace.bronze.customers | 1,000 |
| workspace.bronze.orders | 5,001 |
| workspace.bronze.products | 100 |
| workspace.bronze.reviews | 500 |

### Processing Steps

1. Read source CSV and JSONL files.
2. Load the data into Spark DataFrames.
3. Add ingestion metadata where applicable.
4. Write the datasets as Delta tables.
5. Validate record counts and schemas.

### Expected Outcome

All four datasets are available in the Bronze layer for downstream processing.

## 4. Silver Layer – Data Cleansing and Transformation

**Purpose:** Improve data quality and prepare reliable datasets for analytics.

### 4.1 Customer Transformation

Operations:

- Handle missing customer names.
- Apply text standardization.
- Trim unwanted spaces.
- Validate customer identifiers.
- Maintain data quality status.

Target:

`workspace.silver.customers`

Expected records: 1,000.

### 4.2 Order Transformation

Operations:

- Remove duplicate order records.
- Validate required order fields.
- Apply data cleansing.
- Separate invalid records into quarantine.
- Retain valid order records.

Target tables:

- `workspace.silver.orders`
- `workspace.silver.quarantine_orders`

Reconciliation:

| Metric | Records |
|---|---:|
| Bronze Orders | 5,001 |
| Duplicate Records | 1 |
| Quarantine Records | 1 |
| Silver Orders | 4,999 |

### 4.3 Product Transformation

Operations:

- Validate product identifiers.
- Clean product attributes.
- Standardize text fields.
- Validate product records.

Target:

`workspace.silver.products`

Expected records: 100.

### 4.4 Review Transformation

Operations:

- Read JSONL review data.
- Validate review fields.
- Clean review text.
- Prepare records for analytical processing.

Target:

`workspace.silver.reviews`

Expected records: 500.

## 5. SCD Type 2 Implementation

SCD Type 2 is implemented to preserve historical customer changes.

Target table:

`workspace.silver.dim_customers_scd2`

### Implementation Logic

1. Identify customer records using the business key.
2. Compare incoming customer attributes with current records.
3. Detect changed records.
4. Expire the previous current record.
5. Insert a new record containing the updated attributes.
6. Maintain historical and current versions.

### Validation Results

| Metric | Count |
|---|---:|
| Total Records | 1,001 |
| Current Records | 1,000 |
| Historical Records | 1 |

The implementation was tested for rerun idempotency.

## 6. Gold Layer – Business Data Modeling

**Purpose:** Create analytical tables for reporting and business intelligence.

### 6.1 Dimension Tables

| Table | Records |
|---|---:|
| workspace.gold.dim_customers | 1,000 |
| workspace.gold.dim_products | 100 |
| workspace.gold.dim_date | 365 |

### 6.2 Fact Tables

| Table | Records |
|---|---:|
| workspace.gold.fact_orders | 4,999 |
| workspace.gold.fact_reviews | 500 |

### 6.3 KPI Tables

The following analytical datasets were created:

- Sales summary
- Monthly sales
- Product performance
- Customer spending
- Review analysis

## 7. Business Metrics

The sales summary contains the following results:

| Metric | Value |
|---|---:|
| Total Orders | 4,999 |
| Total Revenue | 12,427,174.77 |
| Total Quantity | 15,042 |
| Average Order Value | 24,859.31 |
| Delivered Orders | 1,172 |
| Cancelled Orders | 1,264 |

These metrics are calculated from the Gold analytical data.

## 8. Pipeline Validation

Validation includes:

- Source and target record count comparison.
- Duplicate detection.
- Null value checks.
- Data type validation.
- Quarantine record validation.
- SCD Type 2 historical record validation.
- Gold fact and dimension count checks.

The order reconciliation completed successfully with a PASS status.

## 9. Workflow Orchestration

The Databricks workflow is named:

`ShopSphere_Workflow_Demo`

Workflow implementation includes:

- Task creation and configuration.
- Task dependencies.
- Retry configuration.
- Failure handling.
- Workflow parameters.
- Scheduling configuration.

The workflow was tested with a simulated source data failure to validate failure logging.

## 10. Pipeline Execution Flow

```text
Source Datasets
      |
      v
Bronze Ingestion
      |
      v
Silver Transformation
      |
      +----> Data Quality Validation
      |
      +----> Quarantine Invalid Records
      |
      v
SCD Type 2 Processing
      |
      v
Gold Dimension Tables
      |
      v
Gold Fact Tables
      |
      v
KPI and Analytical Tables
      |
      v
AI Data Preparation
```

## 11. Final Pipeline Results

| Layer | Dataset | Records |
|---|---|---:|
| Bronze | Customers | 1,000 |
| Bronze | Orders | 5,001 |
| Bronze | Products | 100 |
| Bronze | Reviews | 500 |
| Silver | Customers | 1,000 |
| Silver | Orders | 4,999 |
| Silver | Products | 100 |
| Silver | Reviews | 500 |
| Gold | Fact Orders | 4,999 |
| Gold | Fact Reviews | 500 |

## 12. Conclusion

The ShopSphere data pipeline demonstrates an end-to-end data engineering implementation using Databricks and Delta Lake.

It covers raw data ingestion, data cleansing, quality validation, historical tracking, analytical data modeling, KPI generation, and workflow orchestration.