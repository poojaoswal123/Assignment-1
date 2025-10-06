# Program to calculate cost of painting interior and exterior walls

# Input values
int_wall = float(input("Enter square feet of interior wall: "))
ext_wall = float(input("Enter square feet of exterior wall: "))
cost_per_sqft = float(input("Enter cost per square foot: "))

# Calculate costs
int_cost = int_wall * cost_per_sqft
ext_cost = ext_wall * cost_per_sqft

# Output results
print(f"Cost of painting interior wall: {int_cost}")
print(f"Cost of painting exterior wall: {ext_cost}")