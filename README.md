# ShopSphere – E-commerce Data & AI Platform

An end-to-end E-commerce Data Engineering and Generative AI project built using Databricks, PySpark, Delta Lake, FastAPI, and Google Gemini.

## Project Overview

ShopSphere is a data engineering and AI platform that processes e-commerce datasets, builds analytical data models, and provides an AI-powered conversational product assistant.

The project implements Medallion Architecture (Bronze, Silver, and Gold) and Retrieval-Augmented Generation (RAG).

## Architecture

```text
E-commerce Datasets
        |
        v
Databricks + Delta Lake
        |
        v
Bronze Layer
        |
        v
Silver Layer
        |
        v
Gold Layer
        |
   +----+----------------+
   |                     |
   v                     v
Analytics             AI / RAG
                         |
                    Embeddings
                         |
                    Semantic Search
                         |
                    Google Gemini
                         |
                    FastAPI Backend
                         |
                    Web Chatbot
```

## Technology Stack

- Python
- SQL
- PySpark
- Databricks
- Delta Lake
- Medallion Architecture
- Google Gemini
- Sentence Transformers
- NumPy
- FastAPI
- HTML, CSS, JavaScript
- Databricks SQL Connector

## Key Features

### Data Engineering
- Bronze, Silver, and Gold architecture.
- Data ingestion and transformation.
- Data cleansing and validation.
- Duplicate detection and quarantine.
- SCD Type 2 implementation.
- Fact and dimension modeling.
- Business KPI generation.
- Databricks Workflow orchestration.

### AI and Generative AI
- Product document preparation.
- 384-dimensional product embeddings.
- Semantic similarity search.
- SQL and semantic question classification.
- Gemini-powered question answering.
- Context-aware follow-up questions.
- Persistent conversation history.

## Dataset Summary

| Dataset | Bronze | Silver |
|---|---:|---:|
| Customers | 1,000 | 1,000 |
| Orders | 5,001 | 4,999 |
| Products | 100 | 100 |
| Reviews | 500 | 500 |

## Gold Layer Tables

### Dimensions
- `workspace.gold.dim_customers`
- `workspace.gold.dim_products`
- `workspace.gold.dim_date`

### Facts
- `workspace.gold.fact_orders`
- `workspace.gold.fact_reviews`

### AI and Application Tables
- `workspace.gold.ai_product_documents`
- `workspace.gold.product_embeddings`
- `workspace.gold.rag_interaction_logs`
- `workspace.gold.chat_conversations`

## Project Structure

```text
ecommerce-data-ai-platform/
│
├── ai_chatbot/
│   ├── backend/
│   │   ├── main.py
│   │   ├── rag_pipeline.py
│   │   ├── requirements.txt
│   │   ├── test_databricks.py
│   │   └── test_embeddings.py
│   │
│   ├── frontend/
│   │   ├── index.html
│   │   ├── style.css
│   │   └── script.js
│   │
│   └── .env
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

## Running the Chatbot Locally

### 1. Clone the Repository

```bash
git clone <your-repository-url>
cd ecommerce-data-ai-platform
```

### 2. Create and Activate Virtual Environment

```powershell
python -m venv ai_chatbot/.venv
.\ai_chatbot\.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r ai_chatbot/backend/requirements.txt
```

### 4. Configure Environment Variables

Create `ai_chatbot/.env` and configure:

```env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-3.5-flash-lite

DATABRICKS_SERVER_HOSTNAME=your_databricks_hostname
DATABRICKS_HTTP_PATH=your_warehouse_http_path
DATABRICKS_TOKEN=your_databricks_token
```

Never commit real API keys or access tokens.

### 5. Start Backend

```bash
uvicorn main:app --reload --app-dir ai_chatbot/backend
```

Backend:

`http://127.0.0.1:8000`

Swagger API documentation:

`http://127.0.0.1:8000/docs`

### 6. Start Frontend

Open another terminal:

```bash
python -m http.server 5500 --bind 127.0.0.1 --directory ai_chatbot/frontend
```

Open:

`http://127.0.0.1:5500/index.html`

Both backend and frontend must be running.

The chatbot also requires valid Gemini and Databricks configuration.

## Testing Results

- Bronze ingestion completed for all four datasets.
- Silver transformations completed.
- Order reconciliation passed.
- SCD Type 2 historical tracking validated.
- Gold fact and dimension tables created.
- Product embeddings generated for 100 products.
- Semantic search tested.
- FastAPI chatbot tested.
- Conversation persistence and browser refresh restoration tested.

## Detailed Documentation

Refer to the [`docs/`](docs/) directory for:

1. Project Overview
2. System Architecture
3. Data Pipeline Documentation
4. Data Model and Schema
5. Data Quality and SCD2
6. AI and RAG Documentation
7. API Documentation
8. Testing and Results

## Future Enhancements

- Production deployment of the chatbot.
- Automated monitoring and alerting.
- Improved API authentication and authorization.
- Integration with a managed vector search service.
- Automated data pipeline scheduling and monitoring.
- Enhanced AI evaluation and response quality measurement.

## Project Status

Core data engineering pipelines, AI retrieval functionality, and local conversational application have been implemented and tested.