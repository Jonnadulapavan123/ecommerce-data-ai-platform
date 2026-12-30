# ShopSphere – AI and RAG Documentation

## 1. Introduction

The ShopSphere AI component provides intelligent product discovery and conversational question answering.

It uses Retrieval-Augmented Generation (RAG) to retrieve relevant product information and provide context-aware responses using Google Gemini.

The implementation combines Databricks, Sentence Transformers, NumPy, and Gemini.

## 2. AI Architecture

```text
Databricks Gold Layer
        |
        v
Product Information
        |
        v
Product Document Preparation
        |
        v
Sentence Transformers
        |
        v
384-Dimensional Embeddings
        |
        v
Databricks Embedding Table
        |
        v
User Question
        |
        v
Question Classification
        |
   +----+----------+
   |               |
   v               v
SQL Route     Semantic Route
   |               |
   v               v
Databricks     Vector Similarity
SQL Query      Retrieval
   |               |
   +-------+-------+
           |
           v
      Gemini Model
           |
           v
    Generated Answer
```

## 3. Product Document Preparation

Product information is converted into text documents to support semantic retrieval.

Source:

`workspace.gold.dim_products`

Target:

`workspace.gold.ai_product_documents`

The product document preparation process generates text representations for product information.

Total product documents: 100.

## 4. Embedding Generation

### 4.1 Embedding Model

The project uses:

`sentence-transformers/all-MiniLM-L6-v2`

This model converts text into numerical vector representations.

### 4.2 Embedding Dimensions

Each product document generates a vector containing 384 numerical values.

### 4.3 Target Table

`workspace.gold.product_embeddings`

| Attribute | Value |
|---|---|
| Embedding model | all-MiniLM-L6-v2 |
| Vector dimensions | 384 |
| Product embeddings | 100 |

## 5. Semantic Search

Semantic search retrieves product information based on the meaning of a user's question rather than relying only on exact keyword matching.

### Processing Steps

1. Receive the user's question.
2. Generate an embedding for the question.
3. Load product embeddings from Databricks.
4. Calculate cosine similarity.
5. Rank products based on similarity.
6. Retrieve the top matching product documents.
7. Send retrieved information to Gemini.

### Cosine Similarity

Cosine similarity measures the similarity between two vectors.

\[
\text{Similarity}(A,B)=
\frac{A\cdot B}{\|A\|\|B\|}
\]

The implementation uses NumPy for similarity calculations.

## 6. Question Classification

The chatbot classifies user questions into three categories.

| Category | Description | Example |
|---|---|---|
| SQL | Structured data questions | How many products are available? |
| SEMANTIC | Product recommendations and reviews | Which products have positive reviews? |
| GENERAL | Greetings and general knowledge | Explain PySpark. |

### SQL Questions

SQL questions are converted into read-only queries using Gemini.

The queries access the Gold dimension and fact tables through the Databricks SQL Connector.

### Semantic Questions

Semantic questions use embedding-based retrieval to identify relevant product information.

The retrieved information is passed to Gemini as context.

### General Questions

General questions are handled through Gemini without requiring product retrieval.

## 7. Gemini Integration

The project integrates Google Gemini for response generation.

Configured model:

`gemini-3.5-flash-lite`

The model is used for:

- SQL question classification.
- SQL query generation.
- Context-aware answer generation.
- General question answering.
- Follow-up question contextualization.

The application loads the API key from environment variables.

## 8. Retrieval-Augmented Generation Flow

The RAG process combines retrieval and generation.

### Retrieval

The system retrieves relevant product documents using semantic similarity.

### Augmentation

The retrieved product information is added to the user's question as context.

### Generation

Gemini generates an answer based on the supplied context.

The product-focused response instructions require the model to state when the retrieved information is insufficient rather than inventing product details.

## 9. Conversation Context

The application supports follow-up questions using conversation history.

The `contextualize_question()` function uses recent conversation messages to rewrite a follow-up question into a standalone question.

For example:

- User: Which products have good ratings?
- User: What about their prices?

The second question can be contextualized using the previous conversation before classification and retrieval.

## 10. AI Interaction Logging

The project includes the Databricks table:

`workspace.gold.rag_interaction_logs`

This table was created during AI pipeline development for interaction logging.

The local chatbot also stores conversation messages in:

`workspace.gold.chat_conversations`

## 11. AI Implementation Technologies

| Component | Technology |
|---|---|
| Product data | Databricks Gold tables |
| Embedding generation | Sentence Transformers |
| Embedding model | all-MiniLM-L6-v2 |
| Vector dimensions | 384 |
| Similarity calculation | NumPy |
| SQL retrieval | Databricks SQL Connector |
| LLM | Google Gemini |
| Backend | FastAPI |
| Conversation storage | Databricks Delta table |

## 12. Conclusion

The ShopSphere AI implementation combines structured SQL retrieval, semantic product search, and Generative AI.

It demonstrates how business-ready data can be used to build a conversational AI application with product-aware responses and conversation context.