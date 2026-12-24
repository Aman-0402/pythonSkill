# Step 2: Colours, markers and line styles
# Session 23: Matplotlib


# ==== Colours, markers and line styles ====
# There is also a short form: "ro--" means red, circle markers, dashed line.

# ---- Example ----
import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]

plt.plot(x, [2, 4, 6, 8, 10], color="green", marker="o", linestyle="-", label="solid")
plt.plot(x, [1, 3, 5, 7, 9], color="red", marker="s", linestyle="--", label="dashed")
plt.plot(x, [3, 3, 4, 4, 5], color="#7c3aed", linewidth=3, linestyle=":", label="dotted")

plt.legend()
plt.title("Styles")
plt.show()

# ---- Example ----
import matplotlib.pyplot as plt

plt.plot([1, 2, 3, 4], [1, 4, 9, 16], "ro--")
plt.show()
