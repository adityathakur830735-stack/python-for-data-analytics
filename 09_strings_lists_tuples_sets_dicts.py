# String methods & slicing
raw_text = "  aditya, data analyst, rohtak  "
clean_parts = [part.strip().title() for part in raw_text.split(",")]
print("Cleaned parts:", clean_parts)
print("First item:", clean_parts[0], "| Last item:", clean_parts[-1])

# Lists, Tuples & Sets
scores = [85, 92, 78, 92, 85]
unique_scores = set(scores)          # duplicates hatane ke liye
fixed_config = ("INR", 18, True)     # immutable tuple (jaise currency, tax %, flag)
print("Unique scores:", unique_scores)
print("Fixed config:", fixed_config)

# Dictionary access & safe lookup
order = {"order_id": 101, "amount": 2450, "region": "Asia"}
print("Region:", order.get("region", "Unknown"))
order["status"] = "Delivered"
print("Updated order:", order)