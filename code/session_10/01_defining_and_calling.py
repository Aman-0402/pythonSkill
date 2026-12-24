# Step 1: Defining and calling
# Session 10: Functions


# ==== Defining and calling ====
# Use the keyword def, a name, round brackets, a colon, and an indented body.
# - def only defines the function. Nothing runs yet.
# - Writing greet() (with brackets) calls it, and the body runs.
# - A function must be defined before it is called.

# ---- functions.py ----
def greet():
    print("Hello!")
    print("Welcome to Python")

greet()
greet()

# ==== Forgetting the brackets ====
# Careful: greet without brackets is just the function itself. It does not run.

# ---- Example ----
def greet():
    print("Hello!")

greet
print(type(greet))
