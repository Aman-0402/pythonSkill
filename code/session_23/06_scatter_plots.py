# Step 6: Scatter plots
# Session 23: Matplotlib


# ==== Scatter plots ====
# A scatter plot puts one dot per row, with one number on each axis. It shows whether
# two things are related: do students who study more score more?
# - s=80 sets the size of the dots.
# - The dots climb from left to right: more hours, more marks. We call that a positive
#   relationship.
# - A cloud with no pattern means the two are not related.

# ---- Example ----
import matplotlib.pyplot as plt

hours = [1, 2, 3, 4, 5, 6, 7, 8]
marks = [35, 45, 50, 58, 65, 72, 80, 88]

plt.scatter(hours, marks, color="crimson", s=80)
plt.title("Study hours and marks")
plt.xlabel("Hours studied per day")
plt.ylabel("Marks")
plt.grid(True)
plt.show()
