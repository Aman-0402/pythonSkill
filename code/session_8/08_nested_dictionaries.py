# Step 8: Nested dictionaries
# Session 8: Dictionaries


# ==== Nested dictionaries ====
# A value can be another dictionary. Use one pair of brackets for each level.

# ---- Example ----
students = {
    "Aman": {"age": 20, "city": "Delhi"},
    "Ankit": {"age": 19, "city": "Mumbai"},
}
print(students["Ankit"])
print(students["Ankit"]["city"])
