# Program to calculate Simple Interest

# Input values
p = float(input("Enter principal amount (P): "))
r = float(input("Enter rate of interest (R) in %: "))
t = float(input("Enter time (T) in years: "))

# Calculate Simple Interest
SI = (p * r * t) / 100

# Output result
print(f"Simple Interest is: {SI}")