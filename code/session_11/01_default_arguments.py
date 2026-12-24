# Step 1: Default arguments
# Session 11: Advanced Functions


# ==== Default arguments ====
# A parameter with a default value becomes optional. The caller can leave it out.
# - Parameters without a default come first, then the ones with a default.

# ---- Example ----
def welcome(name, greeting="Hello", punctuation="!"):
    return greeting + ", " + name + punctuation

print(welcome("Aman"))
print(welcome("Aman", "Good morning"))
print(welcome("Aman", "Hi", "?"))
