# Calculated columns
df["Total_Amount"] = df["quantity_sold"] * df["price"]
df["Discount_Amount"] = df["price"] - df["discounted_price"]
df["GST_Amount"] = df["total_revenue"] * 0.18

# Custom function with apply() (thresholds ordered high to low)
def sales_category(total_revenue):
    if total_revenue >= 7000:
        return "High"
    elif total_revenue > 2000:
        return "Medium"
    else:
        return "Low"

df["Sales_Category"] = df["total_revenue"].apply(sales_category)

# Groupby aggregation report
category_report = df.groupby("product_category").agg(
    Total_Revenue=("total_revenue", "sum"),
    Average_Price=("price", "mean"),
    Max_Price=("price", "max"),
    Min_Price=("price", "min"),
    Order_Count=("order_id", "count")
)
print(category_report)