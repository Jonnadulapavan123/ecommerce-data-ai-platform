# ShopSphere – E-commerce Data & AI Platform

## 1. Project Overview

ShopSphere is an end-to-end E-commerce Data Engineering and AI platform built to process, transform, validate, and analyze e-commerce data while enabling AI-powered product recommendations and conversational data exploration.

The platform follows the **Medallion Architecture (Bronze, Silver, and Gold)** using Databricks and Delta Lake. It also integrates Generative AI and Retrieval-Augmented Generation (RAG) to provide intelligent product-related responses.

## 2. Project Objectives

- Build a scalable data processing platform using Databricks and PySpark.
- Implement Bronze, Silver, and Gold data layers.
- Apply data cleansing, validation, deduplication, and reconciliation.
- Implement Slowly Changing Dimension Type 2 (SCD Type 2).
- Build analytical fact and dimension tables.
- Develop AI-powered product search and recommendations.
- Integrate a conversational chatbot with product data.
- Maintain conversation history for returning users.

## 3. Technology Stack

| Category | Technologies |
|---|---|
| Data Engineering | Python, SQL, PySpark |
| Data Platform | Databricks |
| Storage Format | Delta Lake |
| Architecture | Medallion Architecture |
| Data Processing | Spark SQL, PySpark |
| Data Quality | Validation, Deduplication, Reconciliation |
| AI / GenAI | Google Gemini |
| Embeddings | Sentence Transformers |
| Embedding Model | all-MiniLM-L6-v2 |
| Backend | Python, FastAPI |
| Frontend | HTML, CSS, JavaScript |
| Database Connectivity | Databricks SQL Connector |
| API Testing | FastAPI Swagger UI |

## 4. High-Level Architecture

The platform consists of two major components:

### A. Data Engineering Platform

1. Ingest raw customer, order, product, and review datasets into the Bronze layer.
2. Clean and validate records in the Silver layer.
3. Handle duplicate records and quarantine invalid records.
4. Implement SCD Type 2 for customer history tracking.
5. Create Gold dimension and fact tables.
6. Generate business KPIs and analytical datasets.
7. Orchestrate pipeline execution through Databricks Workflows.

### B. AI and Conversational Platform

1. Prepare product documents from the Gold layer.
2. Generate vector embeddings using Sentence Transformers.
3. Store product documents and embeddings in Databricks tables.
4. Retrieve relevant product information using semantic similarity.
5. Classify user questions into SQL, semantic search, or general questions.
6. Generate responses using Google Gemini.
7. Provide a conversational interface through a FastAPI backend and web frontend.
8. Store and retrieve conversation history using Databricks SQL.

## 5. Medallion Architecture

| Layer | Purpose |
|---|---|
| Bronze | Stores raw ingested datasets. |
| Silver | Performs cleansing, validation, deduplication, and data quality processing. |
| Gold | Stores business-ready fact tables, dimension tables, and KPI datasets. |

## 6. Project Dataset Summary

The platform processes four main datasets.

| Dataset | Bronze Records | Silver Records |
|---|---:|---:|
| Customers | 1,000 | 1,000 |
| Orders | 5,001 | 4,999 |
| Products | 100 | 100 |
| Reviews | 500 | 500 |

One duplicate order was removed, and one invalid order was quarantined during the data quality process.

## 7. Key Implementations

- Bronze, Silver, and Gold data pipelines.
- Delta Lake table management.
- SCD Type 2 customer history tracking.
- Data quality checks and reconciliation.
- Fact and dimension table creation.
- Sales and product performance KPIs.
- Product document preparation.
- 384-dimensional product embeddings.
- Semantic similarity-based product retrieval.
- Gemini-powered question answering.
- FastAPI-based chatbot.
- Persistent conversation history.

## 8. Project Outcomes

- Successfully processed customer, order, product, and review datasets.
- Built Gold analytical tables containing 4,999 valid orders.
- Implemented and tested SCD Type 2 customer history tracking.
- Generated embeddings for 100 product documents.
- Implemented semantic product retrieval.
- Developed a working conversational chatbot.
- Implemented conversation storage and history restoration.

## 9. Repository Structure

```text
ecommerce-data-ai-platform/
│
├── ai_chatbot/
│   ├── backend/
│   └── frontend/
│
├── data/
├── docs/
├── logs/
├── notebooks/
├── scripts/
│
├── .gitignore
└── README.md
```

## 10. Project Status

The core data engineering implementation, AI preparation, semantic search, and local chatbot functionality have been implemented and tested.

Further improvements can include production deployment, enhanced security, automated monitoring, and tighter integration between the local chatbot and Databricks analytical logging.