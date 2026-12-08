# Marks sum and average
n = 5
Hindi = int(input("Enter Hindi marks: "))
English = int(input("Enter English marks: "))
Science = int(input("Enter Science marks: "))
Social_Science = int(input("Enter Social Science marks: "))
Maths = int(input("Enter Maths marks: "))
total_marks = Hindi + English + Science + Social_Science + Maths
average_marks = total_marks / n
print("Sum:", total_marks)
print("Average:", average_marks)

# Rectangle & Square
l, b = 7, 8
print("Perimeter of rectangle:", 2 * (l + b))
print("Area of rectangle:", l * b)

side = 8
print("Perimeter of square:", 4 * side)
print("Area of square:", side * side)

# Salary, food bill, GST & discount
annual_salary = 100000
print("Monthly salary:", annual_salary / 12)

chapati, daal, sweets, cold_drink = 60, 78, 90, 50
print("Food total:", chapati + daal + sweets + cold_drink)

total_amount = 3000
gst = 10 / 100 * total_amount
discount = 15 / 100 * total_amount
service_tax = 2 / 100 * total_amount
print("Final bill:", total_amount + gst + service_tax - discount)

# Conversions & Simple Interest
days = int(input("Enter days: "))
print("Hours:", days * 24)

hours = int(input("Enter hours: "))
print("Minutes:", hours * 60)

minutes = int(input("Enter minutes: "))
print("Seconds:", minutes * 60)

km = int(input("Enter kilometers: "))
print("Meters:", km * 1000)

years = int(input("Enter years: "))
print("Months:", years * 12)

celsius = int(input("Enter Celsius: "))
print("Fahrenheit:", celsius * 9 / 5 + 32)

fahrenheit = int(input("Enter Fahrenheit: "))
print("Celsius:", (fahrenheit - 32) * 5 / 9)

P, R, T = 10000, 5, 3
si = P * R * T / 100
print("Simple Interest:", si, "\nTotal amount:", P + si)