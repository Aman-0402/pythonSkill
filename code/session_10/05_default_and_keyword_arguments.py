# Step 5: Default and keyword arguments
# Session 10: Functions


# ==== Default and keyword arguments ====
# A parameter can have a default value. It is used when the caller does not give that
# argument.

# ---- Example ----
def greet(name, greeting="Hello"):
    return greeting + ", " + name

print(greet("Aman"))
print(greet("Aman", "Good morning"))

# ==== Keyword arguments ====
# You can name the argument when you call. The order then does not matter.
# Careful: Parameters with a default must come after those without one: def f(a, b=1) is
# fine, def f(a=1, b) is an error.

# ---- Example ----
def power(base, exponent=2):
    return base ** exponent

print(power(5))
print(power(2, 10))
print(power(exponent=3, base=2))
