# Step 3: Reading a file
# Session 13: File Handling


# ==== Reading a file ====
# First, make a small file to practise on. The next boxes each build their own copy.

# ---- Example ----
with open("fruits.txt", "w") as f:
    f.write("apple\nbanana\ncherry\n")

with open("fruits.txt") as f:
    text = f.read()
print(text)
print(len(text))

# ==== readline and readlines ====
# Each line ends with \n. That is why print leaves a blank line after the first two
# lines.

# ---- Example ----
with open("fruits.txt", "w") as f:
    f.write("apple\nbanana\ncherry\n")

with open("fruits.txt") as f:
    print(f.readline())
    print(f.readline())

with open("fruits.txt") as f:
    print(f.readlines())

# ==== Looping over the lines ====
# strip() removes the \n (and spaces) at the ends of each line.

# ---- Example ----
with open("fruits.txt", "w") as f:
    f.write("apple\nbanana\ncherry\n")

with open("fruits.txt") as f:
    for line in f:
        print(line.strip())

# ==== Reading numbers ====
# Everything you read from a text file is a string. Convert with int() or float() before
# doing maths.

# ---- Example ----
with open("marks.txt", "w") as f:
    f.write("70\n85\n90\n")

total = 0
with open("marks.txt") as f:
    for line in f:
        total += int(line)

print("Total:", total)
