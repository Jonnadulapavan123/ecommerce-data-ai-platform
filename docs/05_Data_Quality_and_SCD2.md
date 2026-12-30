# ShopSphere – Data Quality, Reconciliation and SCD Type 2

## 1. Introduction

Data quality is an important part of the ShopSphere data engineering platform.

The Silver layer applies validation, cleansing, deduplication, and quarantine logic to ensure that downstream analytical tables contain reliable data.

The project also implements Slowly Changing Dimension Type 2 (SCD Type 2) to preserve historical customer information.

## 2. Data Quality Framework

The following quality checks are applied:

- Completeness checks.
- Duplicate record detection.
- Null value validation.
- Data type validation.
- Business rule validation.
- Source-to-target reconciliation.

These checks help identify invalid or inconsistent records before they reach the Gold layer.

## 3. Missing Value Handling

Different columns require different data quality strategies.

Examples of decisions discussed during implementation:

| Data Issue | Handling Strategy |
|---|---|
| Missing customer name | Replace with `Unknown` |
| Missing customer city | Retain NULL or quarantine, depending on validation rule |
| Missing order amount | Replace with 0 or quarantine, depending on business rule |
| Duplicate order | Keep the latest valid record |

The selected strategy should follow the business requirements for each dataset.

## 4. Duplicate Record Handling

Duplicate orders are identified during Silver processing.

The implementation uses record comparison and ordering logic to retain the appropriate valid record.

The duplicate order is removed from the final Silver dataset.

### Order Validation Results

| Metric | Count |
|---|---:|
| Bronze Orders | 5,001 |
| Duplicate Records | 1 |
| Quarantine Records | 1 |
| Silver Orders | 4,999 |

## 5. Quarantine Processing

Invalid records are separated from valid records instead of being silently included in analytical datasets.

The quarantine table is:

`workspace.silver.quarantine_orders`

Expected quarantined records: 1.

This makes invalid records available for further investigation and correction.

## 6. Source-to-Target Reconciliation

Reconciliation verifies that the expected number of valid records reaches the Silver layer.

### Orders Reconciliation Report

| Validation Metric | Result |
|---|---:|
| Bronze Count | 5,001 |
| Duplicate Records | 1 |
| Quarantine Records | 1 |
| Expected Silver Count | 4,999 |
| Actual Silver Count | 4,999 |
| Reconciliation Status | PASS |

The reconciliation confirms that the Silver order count matches the expected result.

## 7. Slowly Changing Dimension Type 2

### 7.1 Introduction

SCD Type 2 is used to maintain historical changes in dimension records.

Instead of updating an existing record directly, the implementation expires the old record and inserts a new version.

This preserves the historical information.

### 7.2 Target Table

`workspace.silver.dim_customers_scd2`

### 7.3 Important SCD Type 2 Concepts

| Attribute | Purpose |
|---|---|
| Business Key | Identifies the customer |
| Surrogate Key | Uniquely identifies each version |
| Effective Start Date | Indicates when a version becomes valid |
| Effective End Date | Indicates when a version expires |
| Current Flag | Identifies the active record |

The actual column names should be checked against the implemented SCD2 notebook.

### 7.4 SCD Type 2 Processing Steps

1. Read incoming customer data.
2. Identify existing customer records using the business key.
3. Compare incoming attributes with current records.
4. Identify changed customer records.
5. Expire the previous current version.
6. Insert a new version with updated attributes.
7. Retain unchanged customer records.
8. Validate current and historical record counts.

### 7.5 Example Scenario

A customer changes their city from Pune to Chennai.

| Customer | City | Record Status |
|---|---|---|
| Customer 103 | Pune | Historical |
| Customer 103 | Chennai | Current |

The old Pune record remains available, while Chennai becomes the current version.

### 7.6 SCD Type 2 Validation Results

| Metric | Count |
|---|---:|
| Total Records | 1,001 |
| Current Records | 1,000 |
| Historical Records | 1 |

One historical customer version was retained after the customer update.

## 8. Idempotency Testing

Idempotency ensures that rerunning the same processing logic does not create unwanted duplicate records or repeated historical changes.

The SCD Type 2 implementation was rerun to validate that unchanged customer records were not unnecessarily inserted again.

The rerun test completed successfully.

## 9. Data Quality Benefits

The implemented data quality framework provides:

- Better analytical accuracy.
- Reduced duplicate records.
- Visibility into invalid records.
- Reliable source-to-target reconciliation.
- Historical customer tracking.
- Improved downstream data consistency.

## 10. Conclusion

The ShopSphere project demonstrates practical data quality engineering through cleansing, validation, deduplication, quarantine processing, reconciliation, and SCD Type 2 implementation.

These techniques help maintain reliable data for analytics and AI applications.