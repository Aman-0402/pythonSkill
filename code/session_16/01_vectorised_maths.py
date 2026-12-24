# Step 1: Vectorised maths
# Session 16: NumPy Operations


# ==== Vectorised maths ====
# Arithmetic on an array happens on every item at once. No loop needed.
# Two arrays of the same shape work item by item.

# ---- Example ----
import numpy as np

a = np.array([10, 20, 30, 40])

print(a + 5)
print(a - 5)
print(a * 3)
print(a / 4)
print(a // 3)
print(a % 3)
print(a ** 2)

# ---- Example ----
import numpy as np

price = np.array([100, 250, 80])
qty = np.array([2, 1, 5])

cost = price * qty
print(cost)
print(cost.sum())

# ==== Maths functions ====
# Use np.sqrt, not math.sqrt: math.sqrt works on one number. np.sqrt works on a whole
# array. Mixing them up gives a TypeError.

# ---- Example ----
import numpy as np

a = np.array([1, 4, 9, 16])
print(np.sqrt(a))

b = np.array([-3, 2, -7])
print(np.abs(b))

c = np.array([1.234, 5.678, 9.1011])
print(np.round(c, 2))
print(np.floor(c))
print(np.ceil(c))

print(np.exp(np.array([0, 1])))
print(np.log(np.array([1, 10])))
