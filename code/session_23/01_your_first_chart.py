# Step 1: Your first chart
# Session 23: Matplotlib


# ==== Your first chart ====
# - plt.plot(x, y) draws a line through the points: x values along the bottom, y values
#   up the side.
# - plt.show() displays the chart. Everything before it is "drawing on the page".
# - Give plot only one list and it uses 0, 1, 2 ... for x.

# ---- Example ----
import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [10, 20, 15, 30, 25]

plt.plot(x, y)
plt.show()

# ==== Labels, title and legend ====
# A chart with no title or labels is unfinished: A reader should understand the chart
# without you standing next to it: a title that says what it shows, axis names with
# units, and a legend if there is more than one line.

# ---- Example ----
import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr", "May"]
sales = [100, 120, 90, 150, 170]
target = [110, 110, 110, 140, 140]

plt.plot(months, sales, label="Sales")
plt.plot(months, target, label="Target")

plt.title("Sales against target")
plt.xlabel("Month")
plt.ylabel("Amount (in thousands)")
plt.legend()
plt.grid(True)
plt.show()
