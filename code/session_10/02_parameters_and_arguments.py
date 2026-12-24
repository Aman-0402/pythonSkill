# Step 2: Parameters and arguments
# Session 10: Functions


# ==== Parameters and arguments ====
# A parameter is a name inside the brackets of def. An argument is the real value you
# pass when you call.

# ---- Example ----
def greet(name):
    print("Hello,", name)

greet("Aman")
greet("Ankit")

# ==== More than one parameter ====
# - Arguments match the parameters by position: the first argument goes to the first
#   parameter.
# - The number of arguments must match the number of parameters.

# ---- Example ----
def add(a, b):
    print(a + b)

add(3, 4)
add("Py", "thon")
