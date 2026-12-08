
import csv
import random
from datetime import datetime, timedelta

random.seed(42)

products = [
    ("P101", "Laptop", "Electronics", 55000),
    ("P102", "Mouse", "Accessories", 500),
    ("P103", "Keyboard", "Accessories", 1200),
    ("P104", "Monitor", "Electronics", 12000),
    ("P105", "Office Chair", "Furniture", 6500),
    ("P106", "USB Cable", "Accessories", 150),
    ("P107", "Printer", "Electronics", 9500),
    ("P108", "Desk", "Furniture", 8000),
    ("P109", "Notebook", "Stationery", 50),
    ("P110", "Pen", "Stationery", 10),
    ("P111", "Headphones", "Accessories", 1800),
    ("P112", "Bookshelf", "Furniture", 4500),
    ("P113", "Desk Lamp", "Electronics", 900),
    ("P114", "File Folder", "Stationery", 30),
    ("P115", "Webcam", "Electronics", 2500)
]

regions = ["North", "South", "East", "West", "Central"]

rows = []

start_date = datetime(2026, 1, 1)

for i in range(150):
    product = random.choice(products)

    order_date = start_date + timedelta(
        days=random.randint(0, 180)
    )

    row = {
        "order_id": f"ORD{i+1:03d}",
        "order_date": order_date.strftime("%Y-%m-%d"),
        "customer_id": f"C{random.randint(101, 130)}",
        "product_id": product[0],
        "product_name": product[1],
        "category": product[2],
        "quantity": random.randint(1, 10),
        "unit_price": product[3],
        "region": random.choice(regions)
    }

    rows.append(row)

# Introduce data quality issues
rows[9]["customer_id"] = ""
rows[19]["quantity"] = -2
rows[29]["unit_price"] = 0
rows[39]["category"] = " Electronics "
rows[49]["order_date"] = "invalid-date"

# Add one duplicate transaction
rows[149] = rows[148].copy()

columns = [
    "order_id", "order_date", "customer_id",
    "product_id", "product_name", "category",
    "quantity", "unit_price", "region"
]

with open("data/retail_sales.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=columns)
    writer.writeheader()
    writer.writerows(rows)

print("Dataset generated successfully!")
print("Total records:", len(rows))
print("File: data/retail_sales.csv")
