// Session 22: Sorting, Merging and Joining
// [question, right answer, [wrong answers], explanation, optional Python that prints the right answer]

export default [
  [`How do you sort by maths with the highest first?`, `df.sort_values("maths", ascending=False)`, [`df.sort("maths", high=True)`, `df.order("maths")`, `df.sort_values("maths", reverse=True)`], `ascending=False puts the biggest first.`],
  [`What does sort_values(["city", "maths"]) do with ties in city?`, `Uses maths to break them`, [`Removes them`, `Leaves a blank`, `Gives an error`], `The list gives the order of sorting.`],
  [`What does reset_index(drop=True) do after sorting?`, `Renumbers the rows and forgets the old numbers`, [`Sorts the rows again`, `Drops the first row`, `Adds a new index column`], `Without drop=True the old index becomes a column.`],
  [`What does pd.concat([jan, feb]) do?`, `Stacks the rows of the two tables`, [`Matches the rows by id`, `Adds the numbers together`, `Compares the tables`], `The tables go in a list.`],
  [`Why use ignore_index=True in concat?`, `To renumber the rows from 0`, [`To ignore the columns`, `To remove duplicates`, `To keep the old numbers`], `Otherwise you see 0, 1, 0, 1.`],
  [`Which is the default kind of join in merge?`, `inner`, [`left`, `right`, `outer`], `Inner keeps only keys found in both tables.`],
  [`Which how= keeps every row of the left table?`, `left`, [`inner`, `right`, `cross`], `Rows with no match get NaN.`],
  [`Which how= keeps every row of both tables?`, `outer`, [`inner`, `left`, `both`], `It is useful for finding what does not match.`],
  [`When the key has a different name in each table, what do you use?`, `left_on and right_on`, [`on_left and on_right`, `key1 and key2`, `rename_on`], `Both columns stay, so drop the extra one.`],
]
