# Worked answers for the practice of session 24: Seaborn
# Show these after the class has tried.

# ==== Exercise 1 ====
# draw a box plot of salary for each department, with a title
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.DataFrame({
    "dept":   ["HR", "HR", "IT", "IT", "IT", "Sales", "Sales", "HR"],
    "salary": [30, 35, 60, 70, 65, 40, 45, 32],
})

sns.boxplot(data=df, x="dept", y="salary")
plt.title("Salary by department")
plt.show()

# ==== Exercise 2 ====
# draw a scatter plot of price against rating, coloured by category
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.DataFrame({
    "price":    [100, 250, 300, 80, 500, 450],
    "rating":   [3.5, 4.0, 4.2, 3.0, 4.8, 4.5],
    "category": ["A", "A", "B", "A", "B", "B"],
})

sns.scatterplot(data=df, x="price", y="rating", hue="category")
plt.show()

# ==== Exercise 3 ====
# print the correlation table and draw it as an annotated heatmap
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.DataFrame({
    "hours":  [1, 2, 3, 4, 5, 6],
    "marks":  [40, 48, 55, 62, 70, 78],
    "absent": [8, 7, 5, 4, 2, 1],
})

corr = df.corr(numeric_only=True)
print(corr)
sns.heatmap(corr, annot=True)
plt.show()
