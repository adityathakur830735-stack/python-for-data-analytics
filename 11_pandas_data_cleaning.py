import pandas as pd

df = pd.read_csv(r"c:\Users\hp\OneDrive\Desktop\amazon_sales_dataset.csv")

# 1. Inspect structure & missing values
print(df.info())
print("Missing values per column:\n", df.isnull().sum())

# 2. Remove exact duplicate rows
df = df.drop_duplicates()

# 3. Fill missing numeric values with median (outliers se safe)
if "rating" in df.columns:
    df["rating"] = df["rating"].fillna(df["rating"].median())

# 4. Fix data types
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
df["Year"] = df["order_date"].dt.year
df["Month"] = df["order_date"].dt.month