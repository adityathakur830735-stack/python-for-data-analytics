import calendar
import random

# Sum of 1 to 25
total = 0
for i in range(1, 26):
    total += i
print("Sum of Natural Numbers:", total)

# Fibonacci series function
def fibo(n):
    items = []
    for i in range(n):
        if i == 0:
            items.append(0)
        elif i == 1:
            items.append(1)
        else:
            items.append(items[i - 1] + items[i - 2])
    return items

print("Fibonacci (7):", fibo(7))

# Remove empty strings from list
names = ["Aditya", "", "Mohit", "Rohit", "", "Aman", "Arun", "", "Sonu", "", "Monu", "Yogesh", "", "Ashu"]
clean_names = [name for name in names if name != ""]
print(clean_names)

# Count order statuses
orders = ["delivered", "Cancelled", "delivered", "Return", "Cancelled", "delivered", "Return", "Return", "delivered"]
delivered = cancelled = returned = 0
for order in orders:
    if order == "delivered":
        delivered += 1
    elif order == "Cancelled":
        cancelled += 1
    elif order == "Return":
        returned += 1
print("Delivered:", delivered, "Cancelled:", cancelled, "Return:", returned)

# Daily restaurant revenue
daily_orders = [450, 344, 234, 100, 189, 679, 576]
print("Total revenue:", sum(daily_orders))