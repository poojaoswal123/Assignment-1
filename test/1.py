# Program to calculate area of rectangle + perimeter of a semicircle

# Input values
length = float(input("Enter value for length: "))
breadth = float(input("Enter value for breadth: "))
radius = float(input("Enter value for radius: "))

# Calculate rectangle area
rect_area = length * breadth

# Calculate semicircle perimeter (half of circumference + diameter)
semicircle_peri = (3.14 * radius) + (2 * radius)

# Total area/perimeter (as per your code)
area_of_peri = rect_area + semicircle_peri

# Output the result
print(f"The total area + semicircle perimeter is: {area_of_peri}")