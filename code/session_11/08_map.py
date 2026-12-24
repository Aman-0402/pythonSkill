# Step 8: map()
# Session 11: Advanced Functions


# ==== map() ====
# map(function, items) applies a function to every item and gives a new sequence of the
# results. Wrap it in list() to see the values.
# Careful: map() does not give a list. print(map(...)) shows something like <map object
# ...>. Use list(map(...)).

# ---- Example ----
nums = [1, 2, 3, 4]
print(list(map(lambda n: n * n, nums)))
print(list(map(str, nums)))
print(list(map(len, ["hi", "python", "a"])))
print(list(map(float, ["1.5", "2", "3.25"])))

# ==== map with a named function ====

# ---- Example ----
def to_fahrenheit(c):
    return c * 9 / 5 + 32

celsius = [0, 20, 37, 100]
print(list(map(to_fahrenheit, celsius)))
