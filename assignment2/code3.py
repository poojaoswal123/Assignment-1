feet = float(input("Enter distance in feet: "))
inch = float(input("Enter distance in inches: "))

# Convert all to inches first
total_inches = (feet * 12) + inch

# Then to cm and meters
cm = total_inches * 2.54
m = cm / 100

print("Distance in meters:", m)
print("Distance in centimeters:", cm)