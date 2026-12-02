# Step 5: the topper
# Remember the BEST total seen so far.
# Replace it when a bigger total comes.

marks = {"Aman": [90, 80, 85], "Riya": [70, 95, 88], "Kabir": [35, 30, 42]}

best_name = ""
best = -1                      # smaller than any real total
for name, scores in marks.items():
    if sum(scores) > best:     # a new best total
        best = sum(scores)
        best_name = name
print("Topper:", best_name, best)

# ---- Who passed? ----
# We collect the names of passed students in a SET.
# A set never keeps the same name twice.
passed = set()
for name, scores in marks.items():
    if sum(scores) / len(scores) >= 40:
        passed.add(name)
print(sorted(passed))          # sorted() puts the names in order
