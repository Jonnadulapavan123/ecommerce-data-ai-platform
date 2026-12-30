import os
from pathlib import Path
from dotenv import load_dotenv
from databricks import sql

# Load environment variables
env_path = Path(__file__).resolve().parents[1] / ".env"
load_dotenv(dotenv_path=env_path)

# Connect to Databricks SQL Warehouse
connection = sql.connect(
    server_hostname=os.getenv("DATABRICKS_SERVER_HOSTNAME"),
    http_path=os.getenv("DATABRICKS_HTTP_PATH"),
    access_token=os.getenv("DATABRICKS_TOKEN")
)

# Test connection
cursor = connection.cursor()

cursor.execute("SELECT 1 AS connection_test")

result = cursor.fetchone()

print("Databricks connection successful!")
print("Test result:", result[0])

cursor.close()
connection.close()