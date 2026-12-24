# Step 4: Appending
# Session 13: File Handling


# ==== Appending ====
# "w" wipes the old content. To add to the end, use "a".
# "w" erases the file: Opening an existing file with "w" throws away what was in it,
# even if you never write anything. Use "a" when you want to keep the old content.

# ---- Example ----
with open("log.txt", "w") as f:
    f.write("Start\n")

with open("log.txt", "a") as f:
    f.write("Step 1\n")
    f.write("Step 2\n")

with open("log.txt") as f:
    print(f.read())

# ---- Work out the output first, then press Run to check ----
with open("w.txt", "w") as f:
    f.write("first\n")

with open("w.txt", "w") as f:
    f.write("second\n")

with open("w.txt") as f:
    print(f.read())
