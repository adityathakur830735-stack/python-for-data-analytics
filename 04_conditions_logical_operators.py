age = 50
if age >= 18:
    print("Eligible for vote")
else:
    print("Not eligible for vote")

math_marks = 79
english_marks = 78
if math_marks >= 33 and english_marks >= 33:
    print("Pass")
else:
    print("Not Pass")

# Vowel check
ch = input("Enter a character: ").lower()
if ch in "aeiou":
    print("Vowel")
else:
    print("Not Vowel")

# Electricity slab & grading examples
units = int(input("Enter unit consumption: "))
if units <= 100:
    print("Bill:", units * 3)
elif units <= 200:
    print("Bill:", units * 5)
else:
    print("Bill:", units * 8)

# Largest of three numbers
n1 = int(input("Enter number 1: "))
n2 = int(input("Enter number 2: "))
n3 = int(input("Enter number 3: "))
if n1 >= n2 and n1 >= n3:
    print("Largest Number:", n1)
elif n2 >= n1 and n2 >= n3:
    print("Largest Number:", n2)
else:
    print("Largest Number:", n3)