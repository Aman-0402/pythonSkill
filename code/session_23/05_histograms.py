# Step 5: Histograms
# Session 23: Matplotlib


# ==== Histograms ====
# A histogram shows how a set of numbers is spread. It cuts the range into bins (ranges
# such as 60-70) and draws a bar for how many values fall in each bin.
# - bins=5 cuts the range into 5 equal pieces. More bins show more detail, fewer give a
#   smoother picture.
# - You can give the bin edges yourself: bins=[40, 50, 60, 70, 80, 90, 100].
# - edgecolor="white" draws a thin line between the bars so you can see each one.
# - Difference from a bar chart: a bar chart compares categories; a histogram shows how
#   one number is distributed.
# axvline draws a vertical line, here at the average. (axhline draws a horizontal one.)
# The seed 42 makes the random numbers, and so the chart, the same every time.

# ---- Example ----
import matplotlib.pyplot as plt

marks = [45, 52, 58, 61, 63, 65, 67, 68, 70, 71, 72, 74, 75, 76, 78, 80, 82, 85, 88, 91, 95]

plt.hist(marks, bins=5, color="teal", edgecolor="white")
plt.title("How the class scored")
plt.xlabel("Marks")
plt.ylabel("Number of students")
plt.show()

# ---- Example ----
import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(42)
heights = rng.normal(loc=165, scale=8, size=500)

plt.hist(heights, bins=20, color="#7c3aed", edgecolor="white")
plt.axvline(heights.mean(), color="red", linestyle="--", label="average")
plt.title("500 heights")
plt.xlabel("cm")
plt.legend()
plt.show()
