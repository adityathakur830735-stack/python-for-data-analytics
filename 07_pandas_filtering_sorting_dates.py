import pandas as pd

df = pd.read_csv(r"c:\Users\hp\OneDrive\Desktop\amazon_sales_dataset.csv")

# Filtering & column selection
high_price = df[df["price"] > 200]
asia_high_rev = df[(df["customer_region"] == "Asia") & (df["total_revenue"] > 2000)]
regions_filter = df[df["customer_region"].isin(["Asia", "Europe"])]
price_range = df[df["price"].between(200, 500)]
selected_cols = df.loc[df["price"] > 300, ["product_category", "price"]]

# Sorting & dates
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
df["Year"] = df["order_date"].dt.year
df_sorted = df.sort_values(by="order_date", ascending=False)