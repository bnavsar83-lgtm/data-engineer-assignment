import sqlite3
import pandas as pd
import os

DB_PATH = "database/sales.db"
OUTPUT_PATH = "output/result_pandas.csv"

os.makedirs("output", exist_ok=True)

conn = sqlite3.connect(DB_PATH)

customers = pd.read_sql("SELECT * FROM customers", conn)
orders = pd.read_sql("SELECT * FROM orders", conn)
items = pd.read_sql("SELECT * FROM items", conn)

conn.close()

customers = customers[(customers.age >= 18) & (customers.age <= 35)]
orders.quantity = orders.quantity.fillna(0).astype(int)

df = customers.merge(orders, on="customer_id") \
              .merge(items, on="item_id")

result = (
    df.groupby(["customer_id", "age", "item_name"], as_index=False)
      .quantity.sum()
)

result = result[result.quantity > 0]
result.columns = ["Customer", "Age", "Item", "Quantity"]

result.to_csv(OUTPUT_PATH, sep=";", index=False)

print("Pandas solution completed")