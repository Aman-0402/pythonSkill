# telecom_churn

Phone and internet customers (1000 rows, a few blank total_charges).

**Story:** A telecom company wants to know why customers leave (churn).

> This is a practice dataset made up for this course, in the style of the data sets on Kaggle. The numbers are not real. Real files from kaggle.com work exactly the same way.

## What is in the file

- `customer_id`: customer number
- `gender, senior_citizen`: about the person
- `tenure_months`: months as a customer
- `contract`: Month-to-month, One year or Two year
- `internet_service`: DSL, Fiber optic or No
- `payment_method`: how they pay
- `monthly_charges, total_charges`: bills in rupees
- `churn`: Yes if the customer left

## Work step by step

Open a new notebook in the same folder as `telecom_churn.csv`. Do one step after each session, and write one sentence under every result.

1. **Session 18.** Load it and look. What share of customers churned (value_counts with normalize=True)?
2. **Session 19.** Filter: month-to-month customers with fiber optic; customers with tenure above 60 months.
3. **Session 20.** Clean: fill blank total_charges with monthly_charges * tenure_months. Add a "churned" column of 1 and 0.
4. **Session 21.** Group: churn rate by contract, by internet_service and by payment_method.
5. **Session 23.** Chart: a bar chart of churn rate by contract; a histogram of tenure_months.
6. **Session 24.** Seaborn: box plot of monthly_charges by churn; countplot of contract with hue="churn".
7. **Session 25.** EDA: which customers are most likely to leave? Write 5 findings and 2 actions.

## Finish

Write a short report: the question, three findings with a chart each, the limits, and what you would do next (session 28).
