# Find sum of digits of a three-digit number
num = int(input("Enter a three-digit number: "))

a = num // 100          # hundreds place
b = (num // 10) % 10    # tens place
c = num % 10            # ones place

sum_digits = a + b + c

print("Sum of digits:", sum_digits)