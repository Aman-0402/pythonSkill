# Worked answers for the practice of session 22: Sorting, Merging and Joining
# Show these after the class has tried.

# ==== Exercise 1 ====
# sort the books by price (highest first) and print the top 2 titles
import pandas as pd

df = pd.DataFrame({
    "title": ["A", "B", "C", "D"],
    "price": [250, 600, 120, 450],
})

print(df.sort_values("price", ascending=False).head(2)["title"])

# ==== Exercise 2 ====
# stack the two tables into one with fresh row numbers, then print it
import pandas as pd

north = pd.DataFrame({"city": ["Delhi", "Noida"], "sales": [100, 80]})
south = pd.DataFrame({"city": ["Chennai", "Kochi"], "sales": [120, 90]})

print(pd.concat([north, south], ignore_index=True))

# ==== Exercise 3 ====
# add each customer's city to the orders (a left join on "cust_id")
import pandas as pd

orders = pd.DataFrame({"order": [1, 2, 3], "cust_id": [10, 20, 10], "amount": [500, 300, 150]})
customers = pd.DataFrame({"cust_id": [10, 20], "city": ["Delhi", "Pune"]})

print(orders.merge(customers, on="cust_id", how="left"))

# ==== Exercise 4 ====
# add a column "tax" that is 18 percent of the amount, then print the table
import pandas as pd

df = pd.DataFrame({"amount": [500, 300, 150, 900]})

df["tax"] = df["amount"] * 0.18
print(df)
