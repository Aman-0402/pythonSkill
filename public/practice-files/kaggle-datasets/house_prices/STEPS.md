# house_prices

House listings in six cities (800 rows, a few blank ages).

**Story:** A buyer wants to know what makes a house expensive.

> This is a practice dataset made up for this course, in the style of the data sets on Kaggle. The numbers are not real. Real files from kaggle.com work exactly the same way.

## What is in the file

- `house_id`: listing number
- `city`: city of the house
- `area_sqft`: size in square feet
- `bedrooms, bathrooms`: counts
- `age_years`: age of the building
- `furnishing`: Unfurnished, Semi-furnished or Furnished
- `price_lakh`: price in lakh rupees

## Work step by step

Open a new notebook in the same folder as `house_prices.csv`. Do one step after each session, and write one sentence under every result.

1. **Session 18.** Load it and look at shape, info and describe.
2. **Session 19.** Filter: houses in Pune under 60 lakh; furnished houses with 3 or more bedrooms.
3. **Session 20.** Clean: fill blank age_years with the median. Add price_per_sqft = price_lakh * 100000 / area_sqft.
4. **Session 21.** Group: average price and price_per_sqft by city and by furnishing.
5. **Session 23.** Chart: a scatter plot of area_sqft against price_lakh, and average price by city as a bar chart.
6. **Session 24.** Seaborn: heatmap of corr(numeric_only=True). Which column links most with price?
7. **Session 25.** EDA: write 5 findings. What would you tell a buyer on a budget?

## Finish

Write a short report: the question, three findings with a chart each, the limits, and what you would do next (session 28).
