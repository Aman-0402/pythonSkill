# weather_daily

A year of daily weather for three cities (1095 rows, some blank readings).

**Story:** A travel site wants to know the best month to visit each city.

> This is a practice dataset made up for this course, in the style of the data sets on Kaggle. The numbers are not real. Real files from kaggle.com work exactly the same way.

## What is in the file

- `date`: the day (2025)
- `city`: Delhi, Mumbai or Bengaluru
- `temp_c`: average temperature in degrees Celsius
- `humidity`: percent
- `rain_mm`: rain that day in millimetres
- `wind_kmph`: wind speed

## Work step by step

Open a new notebook in the same folder as `weather_daily.csv`. Do one step after each session, and write one sentence under every result.

1. **Session 18.** Load it with parse_dates=["date"]. Check info and the blanks.
2. **Session 19.** Filter: days above 40 degrees; rainy days (rain_mm above 0) in Mumbai.
3. **Session 20.** Clean: fill blank temperatures with the average of that city. Add a "month" column.
4. **Session 21.** Group: average temperature and total rain by city and by month.
5. **Session 23.** Chart: monthly average temperature of the three cities as three lines; total rain by month as bars.
6. **Session 24.** Seaborn: box plot of temp_c by city; heatmap of corr() between temperature, humidity and rain.
7. **Session 25.** EDA: write 5 findings. Which month is best to visit each city?

## Finish

Write a short report: the question, three findings with a chart each, the limits, and what you would do next (session 28).
