# Step 2: The with statement
# Session 13: File Handling


# ==== The with statement ====
# If you forget close(), or the program crashes in the middle, the file can stay open.
# The with statement closes it automatically when the block ends. This is the best way
# to work with files.
# - as f gives the file object the name f.
# - The indented lines run while the file is open.
# - When the indent ends, Python closes the file for you.
# f.closed is True after the with block. The file is shut for you.

# ---- Example ----
with open("notes.txt", "w") as f:
    f.write("Line 1\n")
    f.write("Line 2\n")

with open("notes.txt") as f:
    print(f.read())

# ---- Example ----
with open("data.txt", "w") as f:
    f.write("hi")

print(f.closed)
