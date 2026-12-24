# Step 7: Saving a chart
# Session 23: Matplotlib


# ==== Saving a chart ====
# - plt.savefig("my_chart.png") writes the chart to a file. Use .png for pictures, .pdf
#   or .svg for sharp print quality.
# - dpi=200 makes the picture sharper (bigger).
# - bbox_inches="tight" trims the white border so the labels are not cut off.
# - Call savefig before plt.show(). After show on your own computer the chart is cleared
#   and you save a blank picture.
# - On this website the file is saved inside the browser's temporary Python world, so
#   you cannot download it. On your own computer it appears in your folder.
# Make the picture bigger or smaller: plt.figure(figsize=(8, 5)) (width, height in
# inches) before you draw. Wider for long month names, taller for horizontal bars.

# ---- Example ----
import os
import matplotlib.pyplot as plt

plt.bar(["A", "B", "C"], [3, 7, 5], color="teal")
plt.title("Saved chart")

plt.savefig("my_chart.png", dpi=200, bbox_inches="tight")
print("saved:", os.path.exists("my_chart.png"))
plt.show()
