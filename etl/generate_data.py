import csv
import random
from datetime import datetime, timedelta

stores = ["Aurangabad", "Pune", "Mumbai", "Nashik", "Nagpur"]
products = ["Milk", "Bread", "Rice", "Oil", "Soap", "Tea", "Biscuits", "Shampoo"]

with open("data/raw/sales.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["date", "store", "product", "quantity", "price", "total"])
    for i in range(500):
        date = datetime(2026, 1, 1) + timedelta(days=random.randint(0, 30))
        store = random.choice(stores)
        product = random.choice(products)
        qty = random.randint(1, 20)
        price = random.randint(20, 500)
        total = qty * price
        writer.writerow([date.strftime("%Y-%m-%d"), store, product, qty, price, total])

print("Done! 500 rows created in data/raw/sales.csv")