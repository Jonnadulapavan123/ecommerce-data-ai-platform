# ShopSphere – API Documentation

## 1. Introduction

The ShopSphere chatbot backend is developed using FastAPI.

It provides REST API endpoints to process user questions, generate AI responses, check application health, and retrieve previous conversation history.

The backend integrates with the RAG pipeline and Databricks.

## 2. Technology Stack

| Component | Technology |
|---|---|
| Backend framework | FastAPI |
| Programming language | Python |
| Data validation | Pydantic |
| AI integration | Google Gemini |
| Data retrieval | Databricks SQL Connector |
| Embeddings | Sentence Transformers |
| Frontend | HTML, CSS, JavaScript |

## 3. Backend Project Structure

```text id="q2d5h8"
ai_chatbot/
│
├── backend/
│   ├── main.py
│   ├── rag_pipeline.py
│   ├── requirements.txt
│   ├── test_databricks.py
│   └── test_embeddings.py
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
└── .env
```

## 4. API Endpoints

### 4.1 Home Endpoint

**Method:** GET

**Endpoint:** `/`

Purpose: Returns the application welcome message.

Example response:

```json
{
  "message": "Welcome to ShopSphere AI Chatbot!"
}
```

### 4.2 Health Check Endpoint

**Method:** GET

**Endpoint:** `/health`

Purpose: Checks whether the application is running.

Example response:

```json
{
  "status": "healthy",
  "application": "ShopSphere AI Chatbot"
}
```

### 4.3 Chat Endpoint

**Method:** POST

**Endpoint:** `/chat`

Purpose: Processes user questions through the RAG pipeline.

#### Request Body

```json
{
  "question": "How many products are available?",
  "history": [],
  "conversation_id": "your-conversation-id"
}
```

#### Request Fields

| Field | Type | Description |
|---|---|---|
| question | String | User's question |
| history | List | Previous conversation messages |
| conversation_id | String | Identifies the conversation |

#### Processing Flow

1. Receive the user question.
2. Pass the question and history to the RAG pipeline.
3. Classify the question.
4. Execute SQL, semantic retrieval, or general answering.
5. Save the user message.
6. Save the assistant response.
7. Return the result to the frontend.

#### Example Response

The following is an illustrative response structure:

```json
{
  "question": "How many products are available?",
  "question_type": "SQL",
  "answer": "There are 100 products available."
}
```

The actual response can also contain fields such as SQL query, SQL results, or retrieved products depending on the selected route.

### 4.4 Conversation History Endpoint

**Method:** GET

**Endpoint:** `/conversation/{conversation_id}`

Purpose: Retrieves previously stored messages for a conversation.

Example:

```text
GET /conversation/your-conversation-id
```

Example response:

```json
{
  "conversation_id": "your-conversation-id",
  "history": [
    {
      "role": "user",
      "content": "How many products are available?"
    },
    {
      "role": "assistant",
      "content": "There are 100 products available."
    }
  ]
}
```

The returned history contains messages associated with the requested conversation ID.

## 5. Pydantic Request Model

The chatbot uses a Pydantic model to validate incoming requests.

```python
class ChatRequest(BaseModel):
    question: str
    history: list[dict] = Field(default_factory=list)
    conversation_id: str
```

The model ensures that the request contains the required question and conversation identifier.

## 6. Frontend Integration

The frontend uses JavaScript Fetch API to communicate with FastAPI.

The chat endpoint is:

```javascript
const API_URL = "http://127.0.0.1:8000/chat";
```

The frontend sends a POST request containing:

- User question.
- Conversation history.
- Conversation ID.

The backend response is displayed in the chat interface.

## 7. Conversation Persistence

The application maintains a conversation identifier in browser local storage.

Storage key:

`shopsphere_conversation_id`

When the page is refreshed:

1. The frontend retrieves the saved conversation ID.
2. It calls the conversation history endpoint.
3. The backend retrieves messages from Databricks.
4. The frontend restores the previous messages.

This allows conversations to continue after a browser refresh.

## 8. Running the Application

### Step 1: Activate Virtual Environment

From the project root:

```powershell
.\ai_chatbot\.venv\Scripts\Activate.ps1
```

### Step 2: Start FastAPI Backend

```powershell
uvicorn main:app --reload --app-dir ai_chatbot/backend
```

Backend URL:

`http://127.0.0.1:8000`

### Step 3: Open API Documentation

FastAPI provides interactive Swagger documentation.

`http://127.0.0.1:8000/docs`

### Step 4: Start Frontend

Open another terminal and run:

```powershell
python -m http.server 5500 --bind 127.0.0.1 --directory ai_chatbot/frontend
```

Open the frontend:

`http://127.0.0.1:5500/index.html`

Both backend and frontend must be running for the chatbot to work.

## 9. Configuration and Environment Variables

The application reads configuration from:

`ai_chatbot/.env`

The configuration includes:

- `GEMINI_API_KEY`
- `GEMINI_MODEL`
- `DATABRICKS_SERVER_HOSTNAME`
- `DATABRICKS_HTTP_PATH`
- `DATABRICKS_TOKEN`

The `.env` file must not be committed to the Git repository.

## 10. API Testing

The application was tested using FastAPI Swagger UI and local browser requests.

Test scenarios include:

- Home endpoint response.
- Health endpoint response.
- Chat request processing.
- SQL-based product count question.
- Conversation message storage.
- Conversation history retrieval.
- Conversation restoration after browser refresh.

## 11. Conclusion

The FastAPI backend provides the communication layer between the frontend, AI pipeline, and Databricks.

It supports conversational question answering, structured and semantic retrieval, and persistent conversation history.