import pandas as pd

# Value counts (category / payment method distribution)
print(df["product_category"].value_counts())

# Pivot table: rows = category, columns = region, values = total_revenue
pivot = pd.pivot_table(
    df,
    values="total_revenue",
    index="product_category",
    columns="customer_region",
    aggfunc="sum",
    fill_value=0
)
print(pivot)

# Merging two tables (example: regional tax/shipping rules)
region_meta = pd.DataFrame({
    "customer_region": ["Asia", "Europe", "North America"],
    "hub_city": ["Mumbai", "Berlin", "Chicago"]
})
merged_df = pd.merge(df, region_meta, on="customer_region", how="left")
print(merged_df[["customer_region", "hub_city"]].head())