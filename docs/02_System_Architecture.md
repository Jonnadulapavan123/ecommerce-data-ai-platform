# ShopSphere – System Architecture

## 1. Introduction

ShopSphere follows a layered data architecture that combines Databricks-based data engineering with a Generative AI-powered conversational application.

The system has two major components:

1. Data Engineering Architecture
2. AI and RAG Application Architecture

Both components use Databricks as the central data platform.

## 2. Overall System Architecture

```text
                  E-COMMERCE DATA SOURCES
                            |
          +-----------------+-----------------+
          |                 |                 |
       Customers          Orders          Products
                            |
                         Reviews
                            |
                            v
                  DATABRICKS PLATFORM
                            |
                    BRONZE LAYER
                    Raw Delta Tables
                            |
                            v
                    SILVER LAYER
                Cleansing and Validation
                Deduplication and SCD2
                            |
                            v
                     GOLD LAYER
                Fact and Dimension Tables
                Business KPI Tables
                            |
              +-------------+-------------+
              |                           |
              v                           v
       BUSINESS ANALYTICS           AI DATA PREPARATION
                                          |
                                  Product Documents
                                          |
                                  Vector Embeddings
                                          |
                                  Semantic Retrieval
                                          |
                                          v
                                  FASTAPI BACKEND
                                          |
                                    GOOGLE GEMINI
                                          |
                                          v
                                   WEB FRONTEND
                              HTML + CSS + JavaScript
```

## 3. Data Engineering Architecture

### 3.1 Bronze Layer

The Bronze layer stores the raw source datasets in Delta tables.

Source datasets:

- Customers
- Orders
- Products
- Reviews

Responsibilities:

- Ingest source files.
- Preserve source information.
- Add ingestion metadata.
- Maintain the raw data layer for downstream processing.

### 3.2 Silver Layer

The Silver layer performs data cleansing and validation.

Major operations:

- Handle missing values.
- Remove unwanted whitespace.
- Standardize text columns.
- Remove duplicate records.
- Validate records against business rules.
- Separate invalid records into quarantine tables.
- Maintain historical customer records using SCD Type 2.

### 3.3 Gold Layer

The Gold layer contains business-ready analytical datasets.

Dimension tables:

- `workspace.gold.dim_customers`
- `workspace.gold.dim_products`
- `workspace.gold.dim_date`

Fact tables:

- `workspace.gold.fact_orders`
- `workspace.gold.fact_reviews`

KPI and analytical datasets include:

- Sales summary
- Monthly sales
- Product performance
- Customer spending
- Review analysis

## 4. Data Quality and Reconciliation

Data quality checks are applied before data reaches the Gold layer.

Key checks include:

- Record count validation.
- Duplicate identification.
- Null value handling.
- Business rule validation.
- Quarantine processing.
- Source-to-target reconciliation.

Orders reconciliation:

| Metric | Count |
|---|---:|
| Bronze Orders | 5,001 |
| Duplicate Records | 1 |
| Quarantine Records | 1 |
| Expected Silver Orders | 4,999 |
| Actual Silver Orders | 4,999 |
| Reconciliation Status | PASS |

## 5. SCD Type 2 Architecture

SCD Type 2 is implemented to maintain historical changes in customer information.

The implementation maintains:

- Customer business key.
- Surrogate key.
- Historical records.
- Current record indicator.
- Effective dates.

When a tracked customer attribute changes, the existing current record is expired and a new record is inserted.

This allows historical customer information to remain available for analysis.

## 6. AI and RAG Architecture

The AI component uses product information from the Gold layer.

### 6.1 Product Document Preparation

Product information is converted into structured text documents.

These documents are stored in:

`workspace.gold.ai_product_documents`

### 6.2 Embedding Generation

The embedding model used is:

`sentence-transformers/all-MiniLM-L6-v2`

Each product document is converted into a 384-dimensional vector.

Embeddings are stored in:

`workspace.gold.product_embeddings`

### 6.3 Semantic Search

When a user asks a product-related question:

1. Convert the question into an embedding.
2. Compare it with stored product embeddings.
3. Calculate cosine similarity.
4. Retrieve the most relevant product documents.
5. Pass the retrieved context to Gemini.

The retrieval implementation uses NumPy cosine similarity.

## 7. Intelligent Question Classification

The chatbot classifies questions into three categories.

| Category | Purpose | Example |
|---|---|---|
| SQL | Numerical and structured questions | How many products are available? |
| SEMANTIC | Product recommendations and feedback | Which products have good reviews? |
| GENERAL | Greetings and general questions | Explain data engineering. |

### SQL Route

The system generates a read-only SQL query using the available Gold tables, executes it through the Databricks SQL Connector, and formats the results.

### Semantic Route

The system performs embedding-based retrieval and uses relevant product information as context for Gemini.

### General Route

The system uses Gemini to respond to greetings and general questions.

## 8. Application Architecture

### Backend

Technology: FastAPI

Responsibilities:

- Receive user questions.
- Maintain conversation identifiers.
- Load conversation history.
- Invoke the RAG pipeline.
- Return generated responses.
- Store user and assistant messages.

Main API endpoints:

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/health` | Health check |
| POST | `/chat` | Process chatbot questions |
| GET | `/conversation/{conversation_id}` | Retrieve conversation history |

### Frontend

Technologies:

- HTML
- CSS
- JavaScript

Responsibilities:

- Display the chat interface.
- Accept user questions.
- Send requests to FastAPI.
- Display AI responses.
- Restore previous conversations.
- Render formatted Markdown responses.

## 9. Conversation Storage Architecture

Conversation messages are stored in:

`workspace.gold.chat_conversations`

Stored information includes:

- Conversation ID.
- Message ID.
- Role.
- Message content.
- Question type.
- Created timestamp.

The frontend maintains a conversation ID and uses it to retrieve previous messages when the page is refreshed.

## 10. Workflow Orchestration

Databricks Workflows are used to organize and execute pipeline tasks.

The workflow implementation includes:

- Task dependencies.
- Task configuration.
- Retry configuration.
- Failure handling.
- Workflow parameters.
- Scheduled execution configuration.

The demonstration workflow is named:

`ShopSphere_Workflow_Demo`

## 11. Security Considerations

The local application uses environment variables to manage sensitive configuration.

Important configuration values include:

- Gemini API key.
- Databricks server hostname.
- Databricks SQL warehouse HTTP path.
- Databricks access token.

Secrets are stored in the local `.env` file and should not be committed to GitHub.

For production deployment, additional controls should include restricted database permissions, authenticated APIs, secure secret management, and input validation.