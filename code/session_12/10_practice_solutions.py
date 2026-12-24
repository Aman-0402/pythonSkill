# Worked answers for the practice of session 12: Modules and Packages
# Show these after the class has tried.

# ==== Exercise 1 ====
# print the area of a circle with radius 10, rounded to 1 decimal place
import math


print(round(math.pi * 10 ** 2, 1))

# ==== Exercise 2 ====
# pick 3 different names at random from the list
import random

names = ["Aman", "Ankit", "Neha", "Rohit", "Sara"]

print(random.sample(names, 3))

# ==== Exercise 3 ====
# print how many days from 1 Jan 2026 to 25 Dec 2026
from datetime import date


print((date(2026, 12, 25) - date(2026, 1, 1)).days)
