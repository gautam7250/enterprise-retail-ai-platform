import csv
from pathlib import Path

folder = Path("data/raw")

files = [
    "customers.csv",
    "products.csv",
    "orders.csv",
    "order_items.csv",
    "inventory.csv",
    "returns.csv"
]

for filename in files:
    path = folder / filename

    with open(path, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    print(f"{filename:20} | {len(rows):>8,} records")

print("\nChecking referential integrity...")

def load_ids(filename, column):
    with open(folder / filename, encoding="utf-8") as f:
        return {
            row[column]
            for row in csv.DictReader(f)
        }

customer_ids = load_ids("customers.csv", "customer_id")
product_ids = load_ids("products.csv", "product_id")
order_ids = load_ids("orders.csv", "order_id")

with open(folder / "orders.csv", encoding="utf-8") as f:
    for order in csv.DictReader(f):
        assert order["customer_id"] in customer_ids

with open(folder / "order_items.csv", encoding="utf-8") as f:
    for item in csv.DictReader(f):
        assert item["order_id"] in order_ids
        assert item["product_id"] in product_ids

print("PASS: Customer relationships")
print("PASS: Order relationships")
print("PASS: Product relationships")
print("\nSource data validation completed!")