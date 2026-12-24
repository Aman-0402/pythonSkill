# Practice: session 21, Grouping and Aggregation
# Solve each exercise live. Run the whole file, or one exercise at a time.

# ==== Exercise 1 ====
# print the total salary of each department
import pandas as pd

df = pd.DataFrame({
    "dept":   ["HR", "IT", "IT", "HR", "Sales", "IT"],
    "salary": [30, 60, 70, 35, 40, 65],
})

# ==== Exercise 2 ====
# for each department print the number of people, the average salary and the highest salary (use named aggregation)
import pandas as pd

df = pd.DataFrame({
    "dept":   ["HR", "IT", "IT", "HR", "Sales", "IT"],
    "salary": [30, 60, 70, 35, 40, 65],
})

# ==== Exercise 3 ====
# count how many students there are in each city, as percentages
import pandas as pd

df = pd.DataFrame({"city": ["Delhi", "Pune", "Delhi", "Mumbai", "Delhi", "Pune"]})

# ==== Exercise 4 ====
# make a pivot table of average marks with city down the side and gender across the top
import pandas as pd

df = pd.DataFrame({
    "city":   ["Delhi", "Pune", "Delhi", "Pune"],
    "gender": ["M", "F", "F", "M"],
    "marks":  [80, 70, 90, 60],
})
