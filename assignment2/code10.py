# Reverse a three-digit number

# Input number from user
num = int(input("Enter a three-digit number: "))

# Extract digits
hundreds = num // 100         # hundreds place
tens = (num // 10) % 10       # tens place
ones = num % 10               # ones place

# Reverse number
reversed_num = ones * 100 + tens * 10 + hundreds

# Display result
print("Reversed number:", reversed_num)