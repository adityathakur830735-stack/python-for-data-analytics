numbers = [2, 4, 5, 3, 8, 9, 77, 56, 34, 11]
even_numbers = [num for num in numbers if num % 2 == 0]
print(even_numbers)

raw_names = [" Aman ", "Rahul ", "ARun"]
formatted_names = [name.strip().lower() for name in raw_names]
print(formatted_names)

items = ["apple", "mango", "banana"]
prices = [50, 78, 40]
price_dict = {item: price for item, price in zip(items, prices)}
print(price_dict)