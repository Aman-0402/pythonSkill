# Step 6: Exceptions and files
# Session 14: Exception Handling


# ==== Exceptions and files ====
# Last class we checked whether a file exists. A try block is the better way: it handles
# the missing file and other problems.

# ---- Example ----
def read_file(name):
    try:
        with open(name) as f:
            return f.read()
    except FileNotFoundError:
        return "(file not found)"

with open("hello.txt", "w") as f:
    f.write("Hello!")

print(read_file("hello.txt"))
print(read_file("missing.txt"))
