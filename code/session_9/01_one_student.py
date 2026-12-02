# Step 1: one student
# We start small: ONE name and ONE list of marks.

name = "Aman"
scores = [90, 80, 85]
print(name, scores)

# ---- Total and average ----
# sum() adds all the marks. len() counts how many marks there are.
total = sum(scores)
average = total / len(scores)
print(total)      # 255
print(average)    # 85.0

# ---- A neat message ----
# An f-string puts the values inside the text.
# {average:.1f} means: show the number with 1 digit after the point.
print(f"{name} has an average of {average:.1f}")

# ---- Pass or fail ----
# 40 or more is a pass.
if average >= 40:
    print("Pass")
else:
    print("Fail")
