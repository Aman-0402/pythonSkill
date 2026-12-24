# Step 9: Random numbers
# Session 16: NumPy Operations


# ==== Random numbers ====
# NumPy can make a whole array of random numbers in one go, and much faster than the
# random module in a loop.
# The modern way is to make a generator with np.random.default_rng() and ask it for
# numbers.
# The numbers change every run, so this box prints different numbers each time you press
# Run.
# integers excludes the top: Unlike random.randint(1, 6), rng.integers(1, 7) gives 1 to
# 6. The high value is not included. Roll a die with integers(1, 7).

# ---- Example ----
import numpy as np

rng = np.random.default_rng()

print(rng.random(3))
print(rng.integers(1, 7, size=5))
print(rng.random((2, 3)).shape)

# ==== A seed repeats the numbers ====
# The same seed gives the same numbers. That is how a data scientist makes an experiment
# repeatable.

# ---- Example ----
import numpy as np

a = np.random.default_rng(42).random(4)
b = np.random.default_rng(42).random(4)
c = np.random.default_rng(7).random(4)

print(np.array_equal(a, b))
print(np.array_equal(a, c))
