
import csv
import json
import os
import shutil
import logging

SOURCE_DIR = "data/source"
LANDING_DIR = "data/landing"

os.makedirs(LANDING_DIR, exist_ok=True)

logging.basicConfig(
    filename="logs/ingestion.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

CSV_FILES = {
    "customers.csv": [
        "customer_id", "name", "email",
        "city", "registration_date"
    ],
    "products.csv": [
        "product_id", "product_name",
        "category", "price"
    ],
    "orders.csv": [
        "order_id", "customer_id", "product_id",
        "quantity", "amount", "order_date", "status"
    ]
}

def validate_csv(filename, required_columns):
    path = os.path.join(SOURCE_DIR, filename)

    with open(path, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        actual_columns = reader.fieldnames or []

        missing_columns = [
            column for column in required_columns
            if column not in actual_columns
        ]

        if missing_columns:
            raise ValueError(
                f"{filename}: Missing columns {missing_columns}"
            )

        rows = list(reader)

    return len(rows)


def ingest_files():
    for filename, columns in CSV_FILES.items():
        try:
            count = validate_csv(filename, columns)

            source = os.path.join(SOURCE_DIR, filename)
            destination = os.path.join(LANDING_DIR, filename)

            shutil.copy2(source, destination)

            logging.info(
                "%s ingested successfully. Records: %s",
                filename, count
            )

            print(f"{filename}: {count} records ingested")

        except Exception as error:
            logging.error(
                "Failed to ingest %s: %s",
                filename, error
            )
            print(f"Error processing {filename}: {error}")

    # Validate and ingest JSON Lines
    try:
        source = os.path.join(SOURCE_DIR, "reviews.jsonl")
        destination = os.path.join(LANDING_DIR, "reviews.jsonl")

        count = 0

        with open(source, "r", encoding="utf-8") as file:
            for line in file:
                json.loads(line)
                count += 1

        shutil.copy2(source, destination)

        logging.info(
            "reviews.jsonl ingested successfully. Records: %s",
            count
        )

        print(f"reviews.jsonl: {count} records ingested")

    except Exception as error:
        logging.error("Review ingestion failed: %s", error)
        print("Review ingestion failed:", error)


if __name__ == "__main__":
    ingest_files()
