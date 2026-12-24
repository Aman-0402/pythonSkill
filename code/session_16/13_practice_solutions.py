# Worked answers for the practice of session 16: NumPy Operations
# Show these after the class has tried.

# ==== Exercise 1 ====
# turn the prices into prices after a 10 percent discount, rounded to 2 places
import numpy as np

prices = np.array([199.99, 49.5, 1200, 75.25])

print((prices * 0.9).round(2))

# ==== Exercise 2 ====
# use np.where to print "even" or "odd" for each number
import numpy as np

nums = np.arange(1, 9)

print(np.where(nums % 2 == 0, "even", "odd"))

# ==== Exercise 3 ====
# print only the sales that are above the average
import numpy as np

sales = np.array([120, 80, 150, 95, 200])

print(sales[sales > sales.mean()])

# ==== Exercise 4 ====
# make 10 random whole numbers from 1 to 100 and print the biggest
import numpy as np

rng = np.random.default_rng()

r = rng.integers(1, 101, 10)
print(r.max())
