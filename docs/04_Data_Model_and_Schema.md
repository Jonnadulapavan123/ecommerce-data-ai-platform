# ShopSphere – Data Model and Schema Documentation

## 1. Introduction

ShopSphere uses a structured data model based on the Medallion Architecture.

The Gold layer contains business-ready dimension tables, fact tables, and analytical datasets.

The platform also maintains additional tables for AI product documents, embeddings, and chatbot conversation history.

## 2. Catalog and Schema Organization

The project uses the Databricks catalog:

`workspace`

The following schemas organize the data:

| Schema | Purpose |
|---|---|
| workspace.bronze | Raw ingested data |
| workspace.silver | Cleansed and validated data |
| workspace.gold | Business-ready analytical and AI data |

## 3. Bronze Tables

| Table | Description | Records |
|---|---|---:|
| bronze.customers | Raw customer records | 1,000 |
| bronze.orders | Raw order records | 5,001 |
| bronze.products | Raw product records | 100 |
| bronze.reviews | Raw review records | 500 |

## 4. Silver Tables

| Table | Description | Records |
|---|---|---:|
| silver.customers | Cleansed customer data | 1,000 |
| silver.orders | Validated and deduplicated orders | 4,999 |
| silver.products | Cleansed product data | 100 |
| silver.reviews | Cleansed review data | 500 |
| silver.quarantine_orders | Invalid or rejected orders | 1 |
| silver.dim_customers_scd2 | Customer historical records | 1,001 |

## 5. Gold Dimension Tables

### 5.1 dim_customers

Table:

`workspace.gold.dim_customers`

Purpose: Stores customer information for analytical queries.

Expected record count: 1,000.

### 5.2 dim_products

Table:

`workspace.gold.dim_products`

Purpose: Stores product details.

Confirmed columns:

| Column | Description |
|---|---|
| product_id | Product identifier |
| product_name | Product name |
| category | Product category |
| price | Product price |

Expected record count: 100.

### 5.3 dim_date

Table:

`workspace.gold.dim_date`

Purpose: Provides date-related attributes for time-based analysis.

Expected record count: 365.

## 6. Gold Fact Tables

### 6.1 fact_orders

Table:

`workspace.gold.fact_orders`

Purpose: Stores order transaction data for sales analysis.

Expected record count: 4,999.

### 6.2 fact_reviews

Table:

`workspace.gold.fact_reviews`

Purpose: Stores product review information for customer feedback analysis.

Confirmed columns:

| Column | Description |
|---|---|
| review_id | Review identifier |
| customer_sk | Customer surrogate key |
| product_id | Product identifier |
| rating | Customer rating |
| review_text | Review content |

Expected record count: 500.

## 7. Star Schema Overview

The Gold layer follows a dimensional modeling approach.

```text
             dim_customers
                   |
                   |
dim_products --- fact_orders --- dim_date
                   |
                   |
             Sales Analytics


             dim_customers
                   |
                   |
dim_products --- fact_reviews
                   |
                   |
             Review Analytics
```

The fact tables connect business events with descriptive dimension data.

## 8. AI Data Tables

### 8.1 ai_product_documents

Table:

`workspace.gold.ai_product_documents`

Purpose: Stores text documents prepared from product information for semantic retrieval.

Record count: 100.

### 8.2 product_embeddings

Table:

`workspace.gold.product_embeddings`

Purpose: Stores vector embeddings generated from product documents.

| Attribute | Value |
|---|---|
| Embedding model | all-MiniLM-L6-v2 |
| Vector dimensions | 384 |
| Embedding records | 100 |

### 8.3 rag_interaction_logs

Table:

`workspace.gold.rag_interaction_logs`

Purpose: Stores RAG interaction information created during AI pipeline experimentation.

### 8.4 chat_conversations

Table:

`workspace.gold.chat_conversations`

Purpose: Stores chatbot messages for conversation persistence.

Confirmed columns:

| Column | Description |
|---|---|
| conversation_id | Identifies a conversation |
| message_id | Unique message identifier |
| role | User or assistant |
| message | Message content |
| question_type | Classified question category |
| created_at | Message creation timestamp |

## 9. Key Relationships

The main analytical relationships include:

- Customer identifiers connect customer dimensions with order and review data.
- Product identifiers connect product dimensions with order and review data.
- Date-related attributes support time-based sales analysis.
- Customer surrogate keys support historical customer analysis.

Exact foreign-key constraints and all join columns should be verified against the implemented notebook schemas.

## 10. Data Model Summary

| Layer | Table Group | Purpose |
|---|---|---|
| Bronze | Source tables | Raw data storage |
| Silver | Cleansed tables | Data quality and transformation |
| Silver | SCD2 table | Historical customer tracking |
| Gold | Dimension tables | Descriptive business entities |
| Gold | Fact tables | Business transactions and reviews |
| Gold | KPI tables | Business analytics |
| Gold | AI tables | Product documents and embeddings |
| Gold | Conversation table | Chat history persistence |

## 11. Conclusion

The ShopSphere data model supports analytical reporting, historical customer tracking, product recommendations, semantic retrieval, and conversational AI.

The layered structure separates raw data, cleansed data, analytical data, and AI application data.