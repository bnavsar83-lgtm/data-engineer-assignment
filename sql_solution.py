import sqlite3
import csv
import os

DB_PATH = "database/sales.db"
OUTPUT_PATH = "output/result_sql.csv"

os.makedirs("output", exist_ok=True)

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

query = """
SELECT
    c.customer_id AS Customer,
    c.age AS Age,
    i.item_name AS Item,
    CAST(SUM(COALESCE(o.quantity, 0)) AS INTEGER) AS Quantity
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
JOIN items i ON o.item_id = i.item_id
WHERE c.age BETWEEN 18 AND 35
GROUP BY c.customer_id, c.age, i.item_name
HAVING Quantity > 0
ORDER BY c.customer_id;
"""

rows = cursor.execute(query).fetchall()

with open(OUTPUT_PATH, "w", newline="") as file:
    writer = csv.writer(file, delimiter=";")
    writer.writerow(["Customer", "Age", "Item", "Quantity"])
    writer.writerows(rows)

conn.close()

print("SQL solution completed")
