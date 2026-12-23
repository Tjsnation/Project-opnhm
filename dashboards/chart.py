import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/processed/clean_sales.csv")

# Chart 1 - Sales by Store
sales_by_store = df.groupby('store')['total'].sum().sort_values()

plt.figure(figsize=(10, 5))
sales_by_store.plot(kind='barh', color='skyblue')
plt.title('Total Sales by Store - Jan 2026')
plt.xlabel('Total Sales (Rs)')
plt.tight_layout()
plt.savefig("dashboards/sales_by_store.png")
print("Chart saved!")

# Chart 2 - Sales by Product
sales_by_product = df.groupby('product')['total'].sum().sort_values()

plt.figure(figsize=(10, 5))
sales_by_product.plot(kind='bar', color='lightgreen')
plt.title('Total Sales by Product')
plt.ylabel('Total Sales (Rs)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("dashboards/sales_by_product.png")
print("Both charts saved!")