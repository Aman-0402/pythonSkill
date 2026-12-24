# Step 5: Functions are values
# Session 11: Advanced Functions


# ==== Functions are values ====
# In Python a function is a value like any other. You can put it in a variable, a list,
# or pass it to another function.

# ---- Example ----
def shout(text):
    return text.upper() + "!"

say = shout
print(say("hello"))

def apply(func, value):
    return func(value)

print(apply(shout, "python"))
print(apply(len, "python"))
print(apply(abs, -7))
