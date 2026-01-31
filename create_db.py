import sqlite3
import os

DB_PATH = "database/sales.db"

os.makedirs("database", exist_ok=True)

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE customers (
    customer_id INTEGER,
    age INTEGER
)
""")

cursor.execute("""
CREATE TABLE items (
    item_id INTEGER,
    item_name TEXT
)
""")

cursor.execute("""
CREATE TABLE orders (
    order_id INTEGER,
    customer_id INTEGER,
    item_id INTEGER,
    quantity INTEGER
)
""")

cursor.executemany(
    "INSERT INTO customers VALUES (?, ?)",
    [
        (1, 21),
        (2, 23),
        (3, 35),
        (4, 40)
    ]
)

cursor.executemany(
    "INSERT INTO items VALUES (?, ?)",
    [
        (1, 'x'),
        (2, 'y'),
        (3, 'z')
    ]
)

cursor.executemany(
    "INSERT INTO orders VALUES (?, ?, ?, ?)",
    [
        (1, 1, 1, 5),
        (2, 1, 1, 5),
        (3, 2, 1, 1),
        (4, 2, 2, 1),
        (5, 2, 3, 1),
        (6, 3, 3, 1),
        (7, 3, 3, 1),
        (8, 4, 1, 10),
        (9, 4, 2, None)
    ]
)

conn.commit()
conn.close()

print("Database created successfully")