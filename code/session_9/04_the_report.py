# Step 4: the report
# Loop over the dictionary to see EVERY student.

marks = {"Aman": [90, 80, 85], "Riya": [70, 95, 88], "Kabir": [35, 30, 42]}

# items() gives the name and the marks together
print("--- Names and marks ---")
for name, scores in marks.items():
    print(name, scores)

# ---- Add the average ----
print("--- With average ---")
for name, scores in marks.items():
    average = sum(scores) / len(scores)
    print(f"{name}: {average:.1f}")

# ---- Add pass or fail ----
# One-line if/else: value_if_true if condition else value_if_false
print("--- With pass or fail ---")
for name, scores in marks.items():
    average = sum(scores) / len(scores)
    result = "Pass" if average >= 40 else "Fail"
    print(f"{name}: {average:.1f} {result}")
