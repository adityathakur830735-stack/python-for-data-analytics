# Top 5 categories by total revenue
top_categories = (
    df.groupby("product_category")["total_revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
)
print("Top 5 categories:\n", top_categories)

# Monthly revenue trend
df["Year_Month"] = df["order_date"].dt.to_period("M")
monthly_trend = df.groupby("Year_Month")["total_revenue"].sum()
print("Monthly revenue trend:\n", monthly_trend)

# Average order value (AOV) by payment method
aov_by_payment = df.groupby("payment_method")["total_revenue"].mean().sort_values(ascending=False)
print("Average revenue per order by payment method:\n", aov_by_payment)