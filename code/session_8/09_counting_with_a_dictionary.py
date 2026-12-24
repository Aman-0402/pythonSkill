# Step 9: Counting with a dictionary
# Session 8: Dictionaries


# ==== Counting with a dictionary ====
# A very common job: count how many times each item appears. The item is the key and the
# count is the value.

# ---- Count the letters ----
word = "banana"
count = {}
for ch in word:
    if ch in count:
        count[ch] += 1
    else:
        count[ch] = 1
print(count)
