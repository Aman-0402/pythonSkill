# Worked answers for the practice of session 15: NumPy Basics
# Show these after the class has tried.

# ==== Exercise 1 ====
# make the numbers 1 to 20 as a 4 by 5 array and print its shape
import numpy as np


a = np.arange(1, 21).reshape(4, 5)
print(a.shape)

# ==== Exercise 2 ====
# print the last column and the first row
import numpy as np

a = np.arange(1, 13).reshape(3, 4)

print(a[:, -1])
print(a[0])

# ==== Exercise 3 ====
# print only the even numbers of the array
import numpy as np

a = np.arange(1, 11)

print(a[a % 2 == 0])
