# Step 3: The math module
# Session 12: Modules and Packages


# ==== The math module ====

# ---- Example ----
import math

print(math.sqrt(49))
print(math.floor(3.9), math.ceil(3.1))
print(math.factorial(5))
print(math.gcd(12, 18))
print(math.pow(2, 3))

# ==== Example: area of a circle ====

# ---- Example ----
import math

radius = 7
area = math.pi * radius ** 2
print("Area:", round(area, 2))
