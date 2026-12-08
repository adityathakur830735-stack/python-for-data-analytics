# Function with default argument and return value
def calculate_net_amount(amount, discount_pct=0, gst_pct=18):
    after_discount = amount * (1 - discount_pct / 100)
    final_amount = after_discount * (1 + gst_pct / 100)
    return round(final_amount, 2)

bill_1 = calculate_net_amount(1000)
bill_2 = calculate_net_amount(1000, discount_pct=10, gst_pct=18)
print("Bill 1:", bill_1, "| Bill 2:", bill_2)

# Lambda with sorted() for custom sorting
sales_records = [("Electronics", 4500), ("Books", 1200), ("Fashion", 3200)]
sorted_by_revenue = sorted(sales_records, key=lambda row: row[1], reverse=True)
print("Sorted high to low:", sorted_by_revenue)