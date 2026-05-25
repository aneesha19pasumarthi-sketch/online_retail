from faker import Faker
import pandas as pd
import random
 
fake = Faker()
 
# ---------------- CUSTOMERS ----------------
 
customers = []
 
for i in range(1, 101):
 
    customers.append({
        "customer_id": i,
        "first_name": fake.first_name(),
        "last_name": fake.last_name(),
        "email": fake.email(),
        "phone": fake.phone_number()
    })
 
customers_df = pd.DataFrame(customers)
 
customers_df.to_csv("data/customers.csv", index=False)
 
# ---------------- PRODUCTS ----------------
 
products = []
 
product_names = [
    "Laptop",
    "Phone",
    "Keyboard",
    "Mouse",
    "Monitor",
    "Headphones",
    "Tablet",
    "Camera",
    "Printer",
    "Speaker"
]
 
for i in range(1, 51):
 
    products.append({
        "product_id": i,
        "product_name": random.choice(product_names),
        "category": random.choice(["Electronics", "Accessories"]),
        "price": random.randint(100, 5000)
    })
 
products_df = pd.DataFrame(products)
 
products_df.to_csv("data/products.csv", index=False)
 
# ---------------- ORDERS ----------------
 
orders = []
 
for i in range(1, 201):
 
    orders.append({
        "order_id": i,
        "customer_id": random.randint(1, 100),
        "order_date": fake.date_this_year(),
        "total_amount": random.randint(100, 10000)
    })
 
orders_df = pd.DataFrame(orders)
 
orders_df.to_csv("data/orders.csv", index=False)
 
# ---------------- ORDER ITEMS ----------------
 
order_items = []
 
for i in range(1, 501):
 
    quantity = random.randint(1, 5)
 
    price = random.randint(100, 5000)
 
    order_items.append({
        "order_item_id": i,
        "order_id": random.randint(1, 200),
        "product_id": random.randint(1, 50),
        "quantity": quantity,
        "subtotal": quantity * price
    })
 
order_items_df = pd.DataFrame(order_items)
 
order_items_df.to_csv("data/order_items.csv", index=False)
 
print("Large datasets generated successfully.")