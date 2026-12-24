# Step 6: keys(), values() and items()
# Session 8: Dictionaries


# ==== keys(), values() and items() ====
# Three methods give you the parts of a dictionary.

# ---- Example ----
marks = {"maths": 90, "science": 85, "english": 78}
print(list(marks.keys()))
print(list(marks.values()))
print(list(marks.items()))

# ==== Handy functions on the values ====
# Ask: What does sorted(marks) sort, the keys or the values?

# ---- Example ----
marks = {"maths": 90, "science": 85, "english": 78}
print(sum(marks.values()))
print(max(marks.values()))
print(sum(marks.values()) / len(marks))
print(sorted(marks))
