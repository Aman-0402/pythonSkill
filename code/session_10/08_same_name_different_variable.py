# Step 8: Same name, different variable
# Session 10: Functions


# ==== Same name, different variable ====
# If a function assigns to a name, Python makes a new local variable, even if a global
# with the same name exists. The global stays unchanged.

# ---- Work out the output first, then press Run to check ----
x = 10

def change():
    x = 99
    print("inside:", x)

change()
print("outside:", x)

# ==== The global keyword ====
# To really change a global from inside a function, say global first.
# Better habit: Avoid global. Pass values in as arguments and send results out with
# return. The code is then easier to understand and test.

# ---- Example ----
count = 0

def add_one():
    global count
    count += 1

add_one()
add_one()
print(count)

# ---- The better way ----
def add_one(count):
    return count + 1

count = 0
count = add_one(count)
count = add_one(count)
print(count)
