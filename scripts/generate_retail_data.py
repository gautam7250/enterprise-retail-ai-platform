import csv
import random
from pathlib import Path
from datetime import datetime, timedelta, date

random.seed(42)

OUTPUT = Path("data/raw")
OUTPUT.mkdir(parents=True, exist_ok=True)

START_DATE = date(2025, 1, 1)
END_DATE = date(2026, 12, 15)

def random_date(start, end):
    return start + timedelta(days=random.randint(0, (end - start).days))

def timestamp(d):
    return datetime.combine(d, datetime.min.time()).strftime("%Y-%m-%d %H:%M:%S")

def write_csv(filename, rows):
    if not rows:
        return
    with open(OUTPUT / filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

# 1. CUSTOMERS
cities = [
    ("Berlin", "Germany"),
    ("Munich", "Germany"),
    ("Hamburg", "Germany"),
    ("London", "UK"),
    ("Paris", "France"),
    ("Amsterdam", "Netherlands"),
    ("Madrid", "Spain"),
    ("Rome", "Italy"),
    ("Vienna", "Austria"),
    ("Warsaw", "Poland"),
]

segments = ["Regular", "Premium", "Business"]

customers = []

for i in range(1, 5001):
    city, country = random.choice(cities)
    registration = random_date(
        date(2023, 1, 1), END_DATE
    )

    customers.append({
        "customer_id": f"CUST{i:05d}",
        "first_name": f"Customer{i}",
        "last_name": f"User{i}",
        "email": f"customer{i}@example.com",
        "city": city,
        "country": country,
        "customer_segment": random.choice(segments),
        "registration_date": registration.isoformat(),
        "created_at": timestamp(registration),
        "updated_at": timestamp(registration)
    })

write_csv("customers.csv", customers)

# 2. PRODUCTS
categories = {
    "Electronics": ["Laptop", "Headphones", "Monitor", "Keyboard"],
    "Home": ["Chair", "Lamp", "Table", "Storage"],
    "Clothing": ["Jacket", "Shoes", "T-shirt", "Jeans"],
    "Sports": ["Football", "Running Shoes", "Yoga Mat", "Dumbbells"],
    "Beauty": ["Skincare", "Perfume", "Hair Care", "Makeup"]
}

products = []

for i in range(1, 501):
    category = random.choice(list(categories.keys()))
    product_name = random.choice(categories[category])
    price = round(random.uniform(15, 1200), 2)
    cost = round(price * random.uniform(0.45, 0.75), 2)
    created = random_date(date(2023, 1, 1), END_DATE)

    products.append({
        "product_id": f"PROD{i:04d}",
        "product_name": f"{product_name} {i}",
        "category": category,
        "brand": f"Brand{random.randint(1, 20)}",
        "unit_price": price,
        "unit_cost": cost,
        "is_active": random.choice([True, True, True, False]),
        "created_at": timestamp(created),
        "updated_at": timestamp(created)
    })

write_csv("products.csv", products)

product_lookup = {p["product_id"]: p for p in products}

# 3. ORDERS AND ORDER ITEMS
orders = []
order_items = []

for i in range(1, 10001):
    customer = random.choice(customers)
    order_date = random_date(START_DATE, END_DATE)

    status = random.choices(
        ["Delivered", "Shipped", "Pending", "Cancelled"],
        weights=[75, 12, 8, 5]
    )[0]

    order_id = f"ORD{i:06d}"
    item_count = random.randint(1, 4)
    selected_products = random.sample(products, item_count)

    order_total = 0

    for j, product in enumerate(selected_products, start=1):
        quantity = random.randint(1, 3)
        unit_price = float(product["unit_price"])
        unit_cost = float(product["unit_cost"])
        discount = round(
            unit_price * quantity * random.uniform(0, 0.15), 2
        )

        line_total = round(
            unit_price * quantity - discount, 2
        )

        order_total += line_total

        order_items.append({
            "order_item_id": f"ITEM{i:06d}_{j}",
            "order_id": order_id,
            "product_id": product["product_id"],
            "quantity": quantity,
            "unit_price": unit_price,
            "unit_cost": unit_cost,
            "discount_amount": discount,
            "line_total": line_total,
            "created_at": timestamp(order_date),
            "updated_at": timestamp(order_date)
        })

    orders.append({
        "order_id": order_id,
        "customer_id": customer["customer_id"],
        "order_date": order_date.isoformat(),
        "order_status": status,
        "payment_method": random.choice(
            ["Card", "PayPal", "Bank Transfer", "Wallet"]
        ),
        "sales_channel": random.choice(
            ["Online", "Store", "Mobile App"]
        ),
        "shipping_country": customer["country"],
        "order_total": round(order_total, 2),
        "created_at": timestamp(order_date),
        "updated_at": timestamp(order_date)
    })

write_csv("orders.csv", orders)
write_csv("order_items.csv", order_items)

# 4. INVENTORY
inventory = []
warehouse_ids = ["WH001", "WH002", "WH003", "WH004", "WH005"]

for product in products:
    for warehouse in warehouse_ids:
        stock = random.randint(0, 500)

        inventory.append({
            "inventory_id": f"INV_{product['product_id']}_{warehouse}",
            "product_id": product["product_id"],
            "warehouse_id": warehouse,
            "stock_quantity": stock,
            "reorder_level": random.randint(20, 100),
            "snapshot_date": END_DATE.isoformat(),
            "updated_at": timestamp(END_DATE)
        })

write_csv("inventory.csv", inventory)

# 5. RETURNS
returns = []
return_id = 1

delivered_orders = [
    order for order in orders
    if order["order_status"] == "Delivered"
]

items_by_order = {}

for item in order_items:
    items_by_order.setdefault(item["order_id"], []).append(item)

for order in delivered_orders:
    for item in items_by_order[order["order_id"]]:
        if random.random() < 0.04:
            order_date = date.fromisoformat(order["order_date"])
            return_date = order_date + timedelta(
                days=random.randint(1, 30)
            )

            returns.append({
                "return_id": f"RET{return_id:05d}",
                "order_id": order["order_id"],
                "product_id": item["product_id"],
                "return_date": return_date.isoformat(),
                "return_quantity": 1,
                "return_reason": random.choice([
                    "Damaged",
                    "Wrong Product",
                    "Not as Expected",
                    "Changed Mind",
                    "Defective"
                ]),
                "refund_amount": round(
                    item["line_total"] / item["quantity"], 2
                ),
                "created_at": timestamp(return_date),
                "updated_at": timestamp(return_date)
            })

            return_id += 1

write_csv("returns.csv", returns)

print("\nRetail data generation completed!")
print(f"Customers: {len(customers):,}")
print(f"Products: {len(products):,}")
print(f"Orders: {len(orders):,}")
print(f"Order Items: {len(order_items):,}")
print(f"Inventory: {len(inventory):,}")
print(f"Returns: {len(returns):,}")
print(f"\nFiles saved in: {OUTPUT.resolve()}")