# Worked answers for the practice of session 23: Matplotlib
# Show these after the class has tried.

# ==== Exercise 1 ====
# draw a line chart of the temperatures with a title, x label, y label and markers
import matplotlib.pyplot as plt

days = ["Mon", "Tue", "Wed", "Thu", "Fri"]
temp = [31, 33, 30, 34, 32]

plt.plot(days, temp, marker="o")
plt.title("Temperature this week")
plt.xlabel("Day")
plt.ylabel("Temperature (C)")
plt.show()

# ==== Exercise 2 ====
# draw a bar chart of the prices, with a different colour for prices above 300
import matplotlib.pyplot as plt

items = ["pen", "book", "bag", "ruler"]
price = [5, 350, 800, 20]

colors = ["red" if p > 300 else "steelblue" for p in price]
plt.bar(items, price, color=colors)
plt.show()

# ==== Exercise 3 ====
# draw a pie chart of the votes with percentages
import matplotlib.pyplot as plt

parties = ["A", "B", "C"]
votes = [120, 90, 40]

plt.pie(votes, labels=parties, autopct="%1.0f%%")
plt.show()

# ==== Exercise 4 ====
# draw a histogram of the marks with 4 bins and a title
import matplotlib.pyplot as plt

marks = [35, 48, 52, 55, 61, 63, 66, 70, 72, 75, 78, 81, 85, 90, 94]

plt.hist(marks, bins=4)
plt.title("Marks")
plt.show()
