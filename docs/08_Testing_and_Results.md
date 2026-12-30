# ShopSphere – Testing and Results

## 1. Introduction

Testing was performed across the ShopSphere data engineering platform and AI-powered chatbot.

The objective was to validate data ingestion, transformations, data quality, historical tracking, analytical outputs, semantic retrieval, and conversational functionality.

## 2. Data Ingestion Testing

The Bronze layer was tested for successful ingestion of all four source datasets.

| Dataset | Expected Records | Actual Records |
|---|---:|---:|
| Customers | 1,000 | 1,000 |
| Orders | 5,001 | 5,001 |
| Products | 100 | 100 |
| Reviews | 500 | 500 |

**Result:** All four Bronze datasets were successfully ingested.

## 3. Silver Transformation Testing

Silver transformations were validated for cleansing, duplicate handling, and record counts.

| Dataset | Expected Records | Actual Records |
|---|---:|---:|
| Customers | 1,000 | 1,000 |
| Orders | 4,999 | 4,999 |
| Products | 100 | 100 |
| Reviews | 500 | 500 |

Additional validation:

- Duplicate order detection.
- Missing value handling.
- Text cleansing.
- Invalid record quarantine.
- Schema validation.

**Result:** Silver transformation and record reconciliation completed successfully.

## 4. Order Reconciliation Testing

| Metric | Result |
|---|---:|
| Bronze Count | 5,001 |
| Duplicate Records | 1 |
| Quarantine Records | 1 |
| Expected Silver Count | 4,999 |
| Actual Silver Count | 4,999 |
| Status | PASS |

The reconciliation logic confirmed that the expected number of valid records was available in the Silver layer.

## 5. SCD Type 2 Testing

SCD Type 2 was tested using a customer attribute change.

Example:

Customer 103 changed their city from Pune to Chennai.

Validation results:

| Metric | Result |
|---|---:|
| Total Records | 1,001 |
| Current Records | 1,000 |
| Historical Records | 1 |

Additional testing:

- Historical record preservation.
- Current record identification.
- New version insertion.
- Repeated execution.
- Idempotency validation.

**Result:** Historical customer tracking and rerun validation completed successfully.

## 6. Gold Layer Testing

Gold fact and dimension tables were validated.

| Table | Records |
|---|---:|
| dim_customers | 1,000 |
| dim_products | 100 |
| dim_date | 365 |
| fact_orders | 4,999 |
| fact_reviews | 500 |

The KPI tables were also generated and validated.

## 7. Business KPI Validation

The sales summary produced the following results:

| Metric | Result |
|---|---:|
| Total Orders | 4,999 |
| Total Revenue | 12,427,174.77 |
| Total Quantity | 15,042 |
| Average Order Value | 24,859.31 |
| Delivered Orders | 1,172 |
| Cancelled Orders | 1,264 |

These results were obtained from the Gold analytical datasets.

## 8. Databricks Workflow Testing

Workflow:

`ShopSphere_Workflow_Demo`

Testing included:

- Task creation and configuration.
- Workflow parameter configuration.
- Task dependency configuration.
- Retry settings.
- Scheduling configuration.
- Simulated source data failure.
- Failure logging.

A simulated source data failure was introduced, and the failure was successfully logged.

The demonstration trigger was paused after testing.

## 9. AI Embedding Testing

The embedding generation process was tested using:

`sentence-transformers/all-MiniLM-L6-v2`

Validation results:

| Metric | Result |
|---|---:|
| Product Documents | 100 |
| Generated Embeddings | 100 |
| Vector Dimensions | 384 |

**Result:** Product document embedding generation completed successfully.

## 10. Semantic Search Testing

Semantic search was tested using product-related queries.

Validation included:

- Query embedding generation.
- Product vector retrieval.
- Cosine similarity calculation.
- Similarity-based ranking.
- Top product retrieval.

NumPy was used for cosine similarity calculations.

**Result:** Semantic product retrieval was successfully tested.

## 11. Chatbot API Testing

The FastAPI application was tested using local requests and Swagger UI.

| Test Case | Expected Behaviour |
|---|---|
| Home endpoint | Returns welcome message |
| Health endpoint | Returns healthy status |
| Chat endpoint | Processes user questions |
| SQL question | Retrieves structured product information |
| Semantic question | Retrieves relevant product information |
| General question | Generates a general response |
| Conversation endpoint | Retrieves stored messages |

## 12. Conversation Persistence Testing

Conversation persistence was tested using the Databricks table:

`workspace.gold.chat_conversations`

Testing included:

- Saving user messages.
- Saving assistant messages.
- Retrieving messages by conversation ID.
- Restoring conversation history after browser refresh.

Four messages were successfully stored during the initial conversation storage test.

The frontend successfully restored previous conversation messages after refreshing the browser.

## 13. Issues Encountered and Resolutions

| Issue | Resolution |
|---|---|
| Python runtime mismatch during cloud development | Switched to a compatible Python runtime |
| Missing Parquet files during pipeline development | Investigated file paths and ingestion output |
| Databricks SQL connection issues | Configured the SQL connector and environment variables |
| Gemini temporary 503 errors | Retried after temporary service unavailability |
| API CORS issues | Configured FastAPI CORS middleware |
| Frontend button not responding | Added missing JavaScript event listeners |
| Conversation history not loading | Corrected conversation ID handling and history loading |
| Browser URL contained encoded quotation marks | Removed unnecessary quotation marks from conversation ID |

## 14. Final Testing Summary

| Component | Testing Status |
|---|---|
| Bronze Ingestion | Successful |
| Silver Transformation | Successful |
| Data Quality Validation | Successful |
| Order Reconciliation | PASS |
| SCD Type 2 | Successful |
| Gold Layer | Successful |
| KPI Generation | Successful |
| Workflow Failure Logging | Successful |
| Product Embeddings | Successful |
| Semantic Search | Successful |
| FastAPI Backend | Successful |
| Conversation Persistence | Successful |
| Frontend Conversation Restoration | Successful |

## 15. Conclusion

The ShopSphere project demonstrates an end-to-end implementation of a modern data engineering and AI platform.

The testing validates the main data processing layers, data quality framework, historical tracking, analytical datasets, AI retrieval functionality, API integration, and conversation persistence.

The project provides a foundation for further improvements in production deployment, security, monitoring, and automated pipeline execution.