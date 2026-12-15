
import csv
import json
import random
import os
from datetime import date, timedelta

random.seed(42)

SOURCE_DIR = "data/source"
os.makedirs(SOURCE_DIR, exist_ok=True)

cities = ["Hyderabad", "Bangalore", "Chennai", "Mumbai", "Pune"]
categories = ["Electronics", "Fashion", "Home", "Books", "Sports"]

# 1. Generate customers
customers = []

for i in range(1, 1001):
    customers.append({
        "customer_id": i,
        "name": f"Customer_{i}",
        "email": f"customer{i}@example.com",
        "city": random.choice(cities),
        "registration_date": (
            date(2025, 1, 1) +
            timedelta(days=random.randint(0, 700))
        ).isoformat()
    })

# Introduce some data quality issues
customers[10]["city"] = ""
customers[20]["name"] = ""

# 2. Generate products
products = []

for i in range(1, 101):
    products.append({
        "product_id": i,
        "product_name": f"Product_{i}",
        "category": random.choice(categories),
        "price": round(random.uniform(100, 50000), 2)
    })

# 3. Generate orders
orders = []

for i in range(1, 5001):
    orders.append({
        "order_id": i,
        "customer_id": random.randint(1, 1000),
        "product_id": random.randint(1, 100),
        "quantity": random.randint(1, 5),
        "amount": round(random.uniform(100, 50000), 2),
        "order_date": (
            date(2026, 1, 1) +
            timedelta(days=random.randint(0, 348))
        ).isoformat(),
        "status": random.choice(
            ["PLACED", "SHIPPED", "DELIVERED", "CANCELLED"]
        )
    })

# Introduce duplicates and missing values
orders.append(orders[0].copy())
orders[15]["amount"] = ""

# 4. Generate reviews in JSON Lines format
reviews = []

review_texts = [
    "Great product, very useful!",
    "Good quality for the price.",
    "Not satisfied with the product.",
    "Delivery was delayed.",
    "Excellent experience!"
]

for i in range(1, 501):
    reviews.append({
        "review_id": i,
        "customer_id": random.randint(1, 1000),
        "product_id": random.randint(1, 100),
        "rating": random.randint(1, 5),
        "review_text": random.choice(review_texts)
    })

# Write CSV files
def write_csv(filename, records):
    with open(
        os.path.join(SOURCE_DIR, filename),
        "w",
        newline="",
        encoding="utf-8"
    ) as file:
        writer = csv.DictWriter(
            file,
            fieldnames=records[0].keys()
        )
        writer.writeheader()
        writer.writerows(records)

write_csv("customers.csv", customers)
write_csv("products.csv", products)
write_csv("orders.csv", orders)

# Write JSON Lines
with open(
    os.path.join(SOURCE_DIR, "reviews.jsonl"),
    "w",
    encoding="utf-8"
) as file:
    for review in reviews:
        file.write(json.dumps(review) + "\n")

print("ShopSphere datasets generated successfully!")
print("Customers:", len(customers))
print("Products:", len(products))
print("Orders:", len(orders))
print("Reviews:", len(reviews))
