# Step 6: lambda: a function in one line
# Session 11: Advanced Functions


# ==== lambda: a function in one line ====
# A lambda is a small nameless function written in one line: lambda parameters:
# expression. It returns the expression automatically.
# When to use it: Use a lambda for a tiny, one-time function, usually passed to another
# function. For anything longer, write a normal def.

# ---- Example ----
square = lambda n: n * n
add = lambda a, b: a + b
greet = lambda name="friend": "Hello, " + name

print(square(6))
print(add(3, 4))
print(greet())
print(greet("Aman"))
