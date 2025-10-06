# Program to convert kilometers to meters and centimeters

# Input value
km = float(input("Enter distance in kilometers: "))

# Conversions
meters = km * 1000
centimeters = km * 100000

# Output results
print(f"Conversion of {km} km to meters: {meters} m")
print(f"Conversion of {km} km to centimeters: {centimeters} cm")