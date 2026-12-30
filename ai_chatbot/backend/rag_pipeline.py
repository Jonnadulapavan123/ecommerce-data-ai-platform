from dotenv import load_dotenv
from google import genai
import os
from pathlib import Path
from sentence_transformers import SentenceTransformer
import numpy as np
from databricks import sql


env_path = Path(__file__).resolve().parents[1] / ".env"
load_dotenv(dotenv_path=env_path)

# Load environment variables
# load_dotenv()

# Initialize Gemini client
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL = os.getenv(
    "GEMINI_MODEL",
    "gemini-3.5-flash-lite"
)

if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY is missing from .env")

client = genai.Client(api_key=GEMINI_API_KEY)

# Load the same embedding model used in Databricks
embedding_model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

print("Embedding model loaded successfully!")

def execute_sql(query):
    connection = sql.connect(
        server_hostname=os.getenv("DATABRICKS_SERVER_HOSTNAME"),
        http_path=os.getenv("DATABRICKS_HTTP_PATH"),
        access_token=os.getenv("DATABRICKS_TOKEN")
    )

    cursor = connection.cursor()
    cursor.execute(query)

    columns = [column[0] for column in cursor.description]
    rows = cursor.fetchall()

    results = [
        dict(zip(columns, row))
        for row in rows
    ]

    cursor.close()
    connection.close()

    return results

def save_conversation(
    conversation_id,
    message_id,
    role,
    message,
    question_type=None
):
    query = """
        INSERT INTO workspace.gold.chat_conversations
        (conversation_id, message_id, role, message, question_type, created_at)
        VALUES (?, ?, ?, ?, ?, current_timestamp())
    """

    connection = sql.connect(
        server_hostname=os.getenv("DATABRICKS_SERVER_HOSTNAME"),
        http_path=os.getenv("DATABRICKS_HTTP_PATH"),
        access_token=os.getenv("DATABRICKS_TOKEN")
    )

    try:
        with connection.cursor() as cursor:
            cursor.execute(
                query,
                parameters=[
                    conversation_id,
                    message_id,
                    role,
                    message,
                    question_type
                ]
            )
    finally:
        connection.close()
        
def get_conversation_history(conversation_id):
    query = """
        SELECT role, message, question_type, created_at
        FROM workspace.gold.chat_conversations
        WHERE conversation_id = ?
        ORDER BY created_at ASC
    """

    connection = sql.connect(
        server_hostname=os.getenv("DATABRICKS_SERVER_HOSTNAME"),
        http_path=os.getenv("DATABRICKS_HTTP_PATH"),
        access_token=os.getenv("DATABRICKS_TOKEN")
    )

    try:
        with connection.cursor() as cursor:
            cursor.execute(query, [conversation_id])

            rows = cursor.fetchall()

            history = []

            for row in rows:
                history.append({
                    "role": row[0],
                    "content": row[1],
                    "question_type": row[2]
                })

            return history

    finally:
        connection.close()

def contextualize_question(question, history):
    if not history:
        return question

    conversation = ""

    for message in history[-6:]:
        role = message.get("role", "user")
        content = message.get("content", "")

        conversation += f"{role}: {content}\n"

    prompt = f"""
    You are a conversation context assistant.

    Previous conversation:
    {conversation}

    Current question:
    {question}

    Rewrite the current question as a standalone question
    using the previous conversation wherever necessary.

    Rules:
    - Resolve references like "it", "its", "that product",
      and "the second one".
    - Preserve the user's original intent.
    - If the question is already clear, return it unchanged.
    - Return only the rewritten question.
    """

    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=prompt
    )

    return response.text.strip()

# Classify user questions

def classify_question(question: str) -> str:

    prompt = f"""
    You are a question classifier for ShopSphere.

    Classify the user's question into exactly one category:

    SQL:
    Questions about product counts, prices, ratings,
    averages, maximums, minimums, rankings and statistics.

    SEMANTIC:
    Questions about product recommendations, customer
    feedback, reviews, opinions and product descriptions.

    GENERAL:
    Greetings, general knowledge, technology concepts,
    AWS, Python, Spark, data engineering and questions
    about the ShopSphere project.

    Return ONLY one word:
    SQL, SEMANTIC or GENERAL.

    Question: {question}
    """

    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=prompt
    )

    result = response.text.strip().upper()

    if "SQL" in result:
        return "SQL"

    if "SEMANTIC" in result:
        return "SEMANTIC"

    return "GENERAL"


# Generate SQL query using Gemini
def generate_sql_query(question: str) -> str:

    prompt = f"""
    You are an expert Databricks SQL developer.

    Generate a SQL SELECT query to answer the user's question.

    Available tables:

    1. workspace.gold.dim_products
       Columns:
       - product_id
       - product_name
       - category
       - price

    2. workspace.gold.fact_reviews
       Columns:
       - review_id
       - customer_sk
       - product_id
       - rating
       - review_text

    Rules:
    - Generate only SELECT queries.
    - Never generate INSERT, UPDATE, DELETE, DROP or ALTER.
    - For product counts, use COUNT(*).
    - For highest customer rating, calculate AVG(r.rating).
    - Always include the calculated rating in the SELECT columns.
    - Include product_name and average_rating in rating queries.
    - Join products and reviews using product_id.
    - Group by product_id and product_name when calculating ratings.
    - For highest rating, use ORDER BY AVG(r.rating) DESC.
    - Return the top 5 results for rating questions.
    - Use only the provided table and column names.
    - Return only the SQL query without markdown.

    User Question:
    {question}
    """

    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=prompt
    )

    return response.text.strip()

# Convert SQL results into readable text
def format_sql_results(results):

    if not results:
        return "No matching records were found."

    formatted_results = []

    for row in results:
        formatted_results.append(
            ", ".join(
                f"{key}: {value}"
                for key, value in row.items()
            )
        )

    return "\n".join(formatted_results)


def generate_answer(question: str, context: str) -> str:

    prompt = f"""
    You are ShopSphere's AI product assistant.

    Answer using only the product information below.
    If the information is insufficient, say so clearly.

    Product Information:
    {context}

    User Question:
    {question}
    """

    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=prompt
    )

    return response.text


def generate_general_answer(question: str) -> str:

    prompt = f"""
    You are ShopSphere's AI assistant.

    Answer the user's question clearly and accurately.

    Instructions:
    - You can answer general technology and data engineering questions.
    - Explain concepts in simple language.
    - Use practical examples where useful.
    - For AWS, Python, PySpark and SQL questions,
      provide relevant technical explanations.
    - Do not invent ShopSphere project implementation details.
    - If asked about ShopSphere, use only the known
      project information provided below.

    ShopSphere Project Information:
    ShopSphere is an e-commerce data and AI platform.

    Data Engineering:
    - Built using Databricks.
    - Uses Bronze, Silver and Gold medallion architecture.
    - Uses Delta Lake tables.
    - Processes customers, orders, products and reviews.
    - Implements data cleansing and quality checks.
    - Implements SCD Type 2.
    - Supports incremental processing and reconciliation.
    - Uses Databricks Workflows for orchestration.

    Generative AI:
    - Uses Sentence Transformers for embeddings.
    - Uses all-MiniLM-L6-v2 embedding model.
    - Uses cosine similarity for semantic retrieval.
    - Uses Gemini for answer generation.
    - Uses FastAPI for backend APIs.
    - Uses HTML, CSS and JavaScript for frontend.
    - Connects to Databricks SQL for analytical queries.

    User Question:
    {question}
    """

    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=prompt
    )

    return response.text


def load_product_embeddings():

    connection = sql.connect(
        server_hostname=os.getenv("DATABRICKS_SERVER_HOSTNAME"),
        http_path=os.getenv("DATABRICKS_HTTP_PATH"),
        access_token=os.getenv("DATABRICKS_TOKEN")
    )

    cursor = connection.cursor()

    cursor.execute("""
        SELECT product_id, document_text, embedding
        FROM workspace.gold.product_embeddings
    """)

    rows = cursor.fetchall()

    cursor.close()
    connection.close()

    product_ids = [row[0] for row in rows]
    documents = [row[1] for row in rows]
    embeddings = np.array([row[2] for row in rows])

    return product_ids, documents, embeddings


print("Databricks retrieval function created successfully!")


def semantic_search(query, top_k=5):

    # Load product data from Databricks
    product_ids, documents, stored_vectors = load_product_embeddings()

    # Generate query embedding
    query_vector = embedding_model.encode([query])[0]

    # Calculate cosine similarity
    dot_products = np.dot(stored_vectors, query_vector)

    stored_norms = np.linalg.norm(stored_vectors, axis=1)
    query_norm = np.linalg.norm(query_vector)

    similarities = dot_products / (stored_norms * query_norm)

    # Get top matching products
    top_indices = np.argsort(similarities)[::-1][:top_k]

    results = []

    for index in top_indices:
        results.append({
            "product_id": product_ids[index],
            "document": documents[index],
            "similarity_score": float(similarities[index])
        })

    return results



def rag_chat(question, top_k=5, history=None):
    if history is None:
        history = []
        
    # Rewrite follow-up questions using conversation history
    contextual_question = contextualize_question(question, history)

    print("Original Question:", question)
    print("Contextualized Question:", contextual_question)

    # Step 1: Classify the question
    question_type = classify_question(contextual_question)

    # Step 2: SQL-based questions
    if question_type == "SQL":

        sql_query = generate_sql_query(contextual_question)

        cleaned_query = sql_query.strip().rstrip(";")

        if not cleaned_query.upper().startswith("SELECT"):
            raise ValueError("Only SELECT queries are allowed.")

        results = execute_sql(cleaned_query)

        context = format_sql_results(results)

        context = (
            f"Actual database results:\n{context}\n\n"
            "Answer using these actual results. "
            "Do not claim information is missing when it is present."
        )

        answer = generate_answer(
            question=question,
            context=context
        )

        return {
            "question": question,
            "question_type": question_type,
            "answer": answer,
            "sql_query": cleaned_query,
            "sql_results": results
        }

    # Step 3: Semantic RAG questions
    elif question_type == "SEMANTIC":

        results = semantic_search(contextual_question, top_k)

        context = "\n\n".join([
            result["document"]
            for result in results
        ])

        answer = generate_answer(
            question=question,
            context=context
        )

        return {
            "question": question,
            "question_type": question_type,
            "answer": answer,
            "retrieved_products": [
                {
                    "product_id": result["product_id"],
                    "similarity_score": result["similarity_score"]
                }
                for result in results
            ]
        }

    # Step 4: General knowledge questions
    else:

        answer = generate_general_answer(question)

        return {
            "question": question,
            "question_type": "GENERAL",
            "answer": answer
        }



if __name__ == "__main__":

    test_questions = [
        "How many products are available?",
        "Which product has the highest customer rating?",
        "Which electronic products have good customer feedback?",
        "What is AWS?",
        "What is the ShopSphere project about?",
        "Hello!"
    ]

    for question in test_questions:

        print("\n" + "=" * 60)
        print("Question:", question)

        result = rag_chat(question)

        print("Question Type:", result["question_type"])
        print("AI Answer:", result["answer"])
