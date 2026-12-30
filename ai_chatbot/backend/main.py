from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
import uuid
from rag_pipeline import rag_chat, save_conversation, get_conversation_history

# Initialize FastAPI application
app = FastAPI(
    title="ShopSphere AI Chatbot",
    description="AI-powered product assistant using RAG",
    version="1.0.0"
)

# Allow frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

# Root endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to ShopSphere AI Chatbot!"
    }

# Health check endpoint
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "ShopSphere AI Chatbot"
    }


class ChatRequest(BaseModel):
    question: str
    history: list[dict] = Field(default_factory=list)
    conversation_id: str


@app.post("/chat")
def chat(request: ChatRequest):

    result = rag_chat(
        question=request.question,
        top_k=5,
        history=request.history
    )

    # Save user message
    save_conversation(
        conversation_id=request.conversation_id,
        message_id=str(uuid.uuid4()),
        role="user",
        message=request.question
    )

    # Save assistant response
    save_conversation(
        conversation_id=request.conversation_id,
        message_id=str(uuid.uuid4()),
        role="assistant",
        message=result["answer"],
        question_type=result.get("question_type")
    )

    return result

@app.get("/conversation/{conversation_id}")
def load_conversation(conversation_id: str):

    history = get_conversation_history(conversation_id)

    return {
        "conversation_id": conversation_id,
        "history": history
    }