# Step 7: Looping over a dictionary
# Session 8: Dictionaries


# ==== Looping over a dictionary ====
# A plain for loop goes through the keys. Use items() to get keys and values together,
# with unpacking from last class.
# Add values() for the values, and items() for the key and the value together:

# ---- Keys ----
marks = {"maths": 90, "science": 85}

for subject in marks:
    print(subject)

# ---- values() and items() ----
marks = {"maths": 90, "science": 85, "english": 78}

for value in marks.values():
    print(value)

for subject, mark in marks.items():
    print(subject, "->", mark)
