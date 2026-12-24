# superstore_sales

A shop's orders for one year (1500 rows, blank cities and discounts).

**Story:** A shop owner wants to know where the money and the losses are.

> This is a practice dataset made up for this course, in the style of the data sets on Kaggle. The numbers are not real. Real files from kaggle.com work exactly the same way.

## What is in the file

- `order_id`: order number
- `order_date`: date of the order (2025)
- `ship_mode`: delivery speed
- `segment`: type of customer
- `region, city`: where it was sent
- `category, sub_category`: what was sold
- `sales`: amount in rupees
- `quantity`: units bought
- `discount`: share taken off, 0.1 is 10 percent
- `profit`: profit in rupees, negative is a loss

## Work step by step

Open a new notebook in the same folder as `superstore_sales.csv`. Do one step after each session, and write one sentence under every result.

1. **Session 18.** Load it with parse_dates=["order_date"]. Check info and the blanks.
2. **Session 19.** Filter: Technology orders with a discount above 0.1; orders with a negative profit.
3. **Session 20.** Clean: fill blank discounts with 0 and drop rows with no city. Add a "month" column.
4. **Session 21.** Group: total sales and profit by category, by region and by month.
5. **Session 22.** Make a small table of regions with a manager name and merge it onto the orders.
6. **Session 23.** Chart: monthly sales as a line chart, and sales by category as a bar chart.
7. **Session 24.** Seaborn: a scatter plot of discount against profit. Do bigger discounts lose money?
8. **Session 25.** EDA: write 5 findings and 2 actions for the owner.

## Finish

Write a short report: the question, three findings with a chart each, the limits, and what you would do next (session 28).
