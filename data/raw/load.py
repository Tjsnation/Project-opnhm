import csv
import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="YOUR_PASSWORD",
    database="retailpulse"
)
cur = conn.cursor()

with open("data/raw/sales.csv", newline='', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        cur.execute("INSERT IGNORE INTO DimStore (StoreCode, StoreName, City, Region) VALUES (%s,%s,%s,%s)",
                    (row['store'], row['store'], row['store'], 'Maharashtra'))
        cur.execute("INSERT IGNORE INTO DimProduct (SKU, ProductName, Category) VALUES (%s,%s,%s)",
                    (row['product'], row['product'], 'Grocery'))
        cur.execute("SELECT StoreKey FROM DimStore WHERE StoreCode=%s", (row['store'],))
        store_key = cur.fetchone()[0]
        cur.execute("SELECT ProductKey FROM DimProduct WHERE SKU=%s", (row['product'],))
        product_key = cur.fetchone()[0]
        cur.execute("INSERT INTO FactSales (StoreKey, ProductKey, BillNo, SaleDate, Quantity, SalesAmount) VALUES (%s,%s,%s,%s,%s,%s)",
                    (store_key, product_key, 'BILL-'+row['date'], row['date'], row['quantity'], row['total']))

conn.commit()
print("LOADED SUCCESSFULLY!")
conn.close()