# Step 3: Bar charts
# Session 23: Matplotlib


# ==== Bar charts ====
# - plt.bar(categories, heights) draws one bar per category.
# - plt.ylim(0, 100) fixes the up-down range. Start bars at 0, otherwise small
#   differences look huge.
# - color can be one colour or a list of colours, one per bar.

# ---- Example ----
import matplotlib.pyplot as plt

names = ["Aman", "Ankit", "Neha", "Rohit", "Priya"]
maths = [85, 90, 78, 92, 66]

plt.bar(names, maths, color="steelblue")
plt.title("Maths marks")
plt.xlabel("Student")
plt.ylabel("Marks")
plt.ylim(0, 100)
plt.show()
