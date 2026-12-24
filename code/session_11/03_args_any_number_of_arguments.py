# Step 3: *args: any number of arguments
# Session 11: Advanced Functions


# ==== *args: any number of arguments ====
# A parameter with a single star collects all the extra positional arguments into a
# tuple. By habit it is called args.

# ---- Example ----
def total(*args):
    print(args, type(args))
    result = 0
    for n in args:
        result += n
    return result

print(total(1, 2, 3))
print(total(10, 20, 30, 40))
print(total())

# ==== Normal parameters plus *args ====
# Ask: Which built-in function takes any number of arguments? Hint: you have used it
# since Session 1.

# ---- Example ----
def show(first, *others):
    print("first:", first)
    print("others:", others)

show(1)
show(1, 2, 3)
