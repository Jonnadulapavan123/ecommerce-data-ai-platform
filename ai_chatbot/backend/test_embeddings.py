import os
from pathlib import Path
from dotenv import load_dotenv
from databricks import sql

env_path = Path(__file__).resolve().parents[1] / ".env"
load_dotenv(env_path)

connection = sql.connect(
    server_hostname=os.getenv("DATABRICKS_SERVER_HOSTNAME"),
    http_path=os.getenv("DATABRICKS_HTTP_PATH"),
    access_token=os.getenv("DATABRICKS_TOKEN")
)

cursor = connection.cursor()

cursor.execute("""
    SELECT product_id, document_text, embedding
    FROM workspace.gold.product_embeddings
    LIMIT 5
""")

rows = cursor.fetchall()

print("Retrieved product embeddings:")

for row in rows:
    print("Product ID:", row[0])
    print("Embedding dimensions:", len(row[2]))
    print("-" * 50)

cursor.close()
connection.close()