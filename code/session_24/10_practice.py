# Practice: session 24, Seaborn
# Solve each exercise live. Run the whole file, or one exercise at a time.

# ==== Exercise 1 ====
# draw a box plot of salary for each department, with a title
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.DataFrame({
    "dept":   ["HR", "HR", "IT", "IT", "IT", "Sales", "Sales", "HR"],
    "salary": [30, 35, 60, 70, 65, 40, 45, 32],
})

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
