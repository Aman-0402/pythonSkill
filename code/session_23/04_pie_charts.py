# Step 4: Pie charts
# Session 23: Matplotlib


# ==== Pie charts ====
# - labels= names each slice.
# - autopct="%1.1f%%" prints each slice's percentage with one decimal place.
# - startangle=90 starts the first slice at the top.
# - plt.axis("equal") keeps the pie round.
# When not to use a pie: A pie works only for a few parts (about 5 or fewer) that add up
# to a whole. For many categories, or for comparing sizes accurately, a bar chart is
# easier to read.

# ---- Example ----
import matplotlib.pyplot as plt

items = ["Pens", "Books", "Bags", "Rulers"]
sales = [40, 25, 20, 15]

plt.pie(sales, labels=items, autopct="%1.1f%%", startangle=90)
plt.title("Share of sales")
plt.axis("equal")
plt.show()

# ---- Example ----
import matplotlib.pyplot as plt

items = ["Pens", "Books", "Bags", "Rulers"]
sales = [40, 25, 20, 15]
explode = [0.1, 0, 0, 0]

plt.pie(sales, labels=items, autopct="%d%%", explode=explode, shadow=True,
        colors=["#2563eb", "#f59e0b", "#10b981", "#ef4444"])
plt.title("Pull out the biggest slice")
plt.show()
