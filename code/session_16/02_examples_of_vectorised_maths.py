# Step 2: Examples of vectorised maths
# Session 16: NumPy Operations


# ==== Celsius to Fahrenheit ====

# ---- Example ----
import numpy as np

celsius = np.array([0, 25, 37, 100])
fahrenheit = celsius * 9 / 5 + 32
print(fahrenheit)
