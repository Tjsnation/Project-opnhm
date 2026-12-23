import pandas as pd

# 1. Extract - read raw data
df = pd.read_csv("data/raw/sales.csv")

print("Before cleaning:", df.shape)
print(df.head())

# 2. Transform - clean it
df['date'] = pd.to_datetime(df['date'])
df = df.drop_duplicates()
df = df[df['quantity'] > 0]
df['month'] = df['date'].dt.month

# 3. Load - save cleaned data
df.to_csv("data/processed/clean_sales.csv", index=False)

print("After cleaning:", df.shape)
print("Saved to data/processed/clean_sales.csv")
print(df.groupby('store')['total'].sum())