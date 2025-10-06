# Swap two numbers without using a third variable

# Input numbers from user
x = int(input("Enter first number: "))
y = int(input("Enter second number: "))

# Display numbers before swapping
print(f"Before swapping: x = {x}, y = {y}")

# Swap without third variable using arithmetic
x = x + y
y = x - y
x = x - y

# Display numbers after swapping
print(f"After swapping: x = {x}, y = {y}")