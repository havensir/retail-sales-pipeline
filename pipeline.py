import pandas as pd

sales = pd.read_csv("sales.csv")
products = pd.read_csv("products.csv")

sales["product_id"] = sales["product_id"].str.strip().str.upper()
products["product_id"] = products["product_id"].str.strip().str.upper()

sales["revenue"] = sales["quantity"] * sales["unit_price"]

# create a new DataFrame that uses merge() with on="product_id" and how="left" so every sale stays in the result. Then use fillna("Uncategorized") on the category column and groupby() to sum revenue by category. Run it with py pipeline.py.

merged = pd.merge(sales, products, on="product_id", how="left")
merged["category"] = merged["category"].fillna("Uncategorized")
result = merged.groupby("category")["revenue"].sum()

# print the result to the console for now, will change later to write to a file
print(result)
print("Total Revenue: ", result.sum())