// One printable cheat sheet per topic: a table of "what I want" against "what I write".
export type Row = [what: string, code: string, note?: string]
export type Group = { title: string; rows: Row[] }
export type Sheet = { id: string; title: string; sessions: string; groups: Group[] }

export const sheets: Sheet[] = [
  {
    id: 'basics',
    title: 'Python basics',
    sessions: '1 to 5',
    groups: [
      {
        title: 'Output, input and variables',
        rows: [
          ['Show something', 'print("Hello", name)', 'items are separated by a space'],
          ['Ask the user', 'name = input("Name: ")', 'always gives text'],
          ['Make a number from text', 'age = int(input("Age: "))', 'float() for decimals'],
          ['Check a type', 'type(3.5)', "<class 'float'>"],
          ['A comment', '# this line is ignored', ''],
        ],
      },
      {
        title: 'Numbers and operators',
        rows: [
          ['Add, subtract, multiply, divide', '+  -  *  /', '7 / 2 is 3.5'],
          ['Whole-number division, remainder', '7 // 2   7 % 2', '3 and 1'],
          ['Power', '2 ** 3', '8'],
          ['Compare', '==  !=  <  >  <=  >=', 'gives True or False'],
          ['Combine conditions', 'age > 18 and city == "Delhi"', 'or, not'],
          ['Round', 'round(3.14159, 2)', '3.14'],
        ],
      },
      {
        title: 'Strings',
        rows: [
          ['Length', 'len("python")', '6'],
          ['Pick a letter or a piece', '"python"[0]   "python"[1:4]', "'p' and 'yth' (end not included)"],
          ['Reverse', '"python"[::-1]', "'nohtyp'"],
          ['Upper, lower, title', 's.upper()  s.lower()  s.title()', ''],
          ['Remove spaces at the ends', 's.strip()', ''],
          ['Replace, split, join', 's.replace("a", "b")  s.split(",")  "-".join(list)', ''],
          ['Put values in text', 'f"{name} scored {marks:.1f}"', 'f-string'],
          ['Is it inside?', '"th" in "python"', 'True'],
        ],
      },
      {
        title: 'Decisions and loops',
        rows: [
          ['If / else', 'if x > 5:\n    ...\nelif x > 2:\n    ...\nelse:\n    ...', 'indent with 4 spaces'],
          ['Repeat a number of times', 'for i in range(5):', '0 to 4'],
          ['Repeat for each item', 'for item in items:', ''],
          ['Repeat while true', 'while x < 10:', 'change x inside or it never stops'],
          ['Stop or skip', 'break   continue', ''],
          ['Number and item together', 'for i, item in enumerate(items):', ''],
        ],
      },
    ],
  },
  {
    id: 'collections',
    title: 'Lists, tuples, sets and dictionaries',
    sessions: '6 to 9',
    groups: [
      {
        title: 'Lists (can change)',
        rows: [
          ['Make one', 'marks = [72, 85, 60]', ''],
          ['Add at the end, or at a place', 'marks.append(90)   marks.insert(0, 50)', ''],
          ['Remove', 'marks.remove(60)   marks.pop()   del marks[0]', ''],
          ['Sort', 'marks.sort()   sorted(marks)', 'sort changes the list'],
          ['Sum, biggest, smallest, count', 'sum(m)  max(m)  min(m)  len(m)', ''],
          ['New list from a list', '[m + 5 for m in marks if m > 60]', 'list comprehension'],
        ],
      },
      {
        title: 'Tuples (cannot change) and sets (no repeats)',
        rows: [
          ['Tuple', 'point = (3, 4)', 'point[0] is 3'],
          ['Unpack', 'x, y = point', ''],
          ['Set', 's = {1, 2, 2, 3}', '{1, 2, 3}'],
          ['Both sets share / combined / only in a', 'a & b    a | b    a - b', ''],
          ['Remove repeats from a list', 'list(set(items))', 'order is lost'],
        ],
      },
      {
        title: 'Dictionaries (key and value)',
        rows: [
          ['Make one', 'd = {"name": "Aman", "age": 20}', ''],
          ['Read a value', 'd["name"]   d.get("city", "unknown")', 'get does not crash'],
          ['Add or change', 'd["city"] = "Delhi"', ''],
          ['Remove', 'del d["age"]   d.pop("age")', ''],
          ['Loop over all', 'for key, value in d.items():', 'keys()  values()'],
          ['Is the key there?', '"name" in d', ''],
          ['Count things', 'counts[w] = counts.get(w, 0) + 1', ''],
        ],
      },
    ],
  },
  {
    id: 'code',
    title: 'Functions, files and errors',
    sessions: '10 to 14',
    groups: [
      {
        title: 'Functions',
        rows: [
          ['Define and call', 'def add(a, b):\n    return a + b\n\nadd(2, 3)', 'return gives the answer back'],
          ['Default value', 'def hi(name="friend"):', ''],
          ['Any number of values', 'def total(*nums):', 'nums is a tuple'],
          ['Small one-line function', 'square = lambda x: x * x', ''],
          ['Apply to every item', 'list(map(square, nums))', ''],
        ],
      },
      {
        title: 'Modules',
        rows: [
          ['Use a library', 'import math\nmath.sqrt(16)', ''],
          ['Short name', 'import numpy as np', ''],
          ['One thing from it', 'from random import choice', ''],
          ['Your own module', 'import shapes', 'shapes.py in the same folder'],
          ['Today and date maths', 'from datetime import date\ndate.today()', ''],
        ],
      },
      {
        title: 'Files',
        rows: [
          ['Read everything', 'with open("a.txt") as f:\n    text = f.read()', 'with closes the file for you'],
          ['Read line by line', 'for line in f:', 'line.strip() removes the newline'],
          ['Write (replaces the file)', 'with open("a.txt", "w") as f:\n    f.write("hi\\n")', ''],
          ['Add to the end', 'open("a.txt", "a")', ''],
          ['Does it exist?', 'import os\nos.path.exists("a.txt")', ''],
        ],
      },
      {
        title: 'Errors',
        rows: [
          ['Catch an error', 'try:\n    x = int(text)\nexcept ValueError:\n    x = 0', ''],
          ['Always run at the end', 'finally:', ''],
          ['Raise your own', 'raise ValueError("too short")', ''],
          ['Common errors', 'ValueError  TypeError  KeyError  IndexError  FileNotFoundError  ZeroDivisionError', ''],
        ],
      },
    ],
  },
  {
    id: 'numpy',
    title: 'NumPy',
    sessions: '15 to 16',
    groups: [
      {
        title: 'Make arrays',
        rows: [
          ['From a list', 'a = np.array([1, 2, 3])', ''],
          ['A range of numbers', 'np.arange(1, 10, 2)', '1, 3, 5, 7, 9'],
          ['Evenly spaced', 'np.linspace(0, 1, 5)', ''],
          ['Zeros, ones, random', 'np.zeros((2, 3))  np.ones(4)  rng.integers(1, 100, 5)', 'rng = np.random.default_rng(1)'],
          ['Change the shape', 'a.reshape(3, 4)', 'a.shape tells the size'],
        ],
      },
      {
        title: 'Pick and filter',
        rows: [
          ['One item, row, column', 'a[1, 2]   a[0]   a[:, 1]', ''],
          ['Part of it', 'a[1:3]   a[-2:]', ''],
          ['Keep matching values', 'a[a > 5]', 'a boolean mask'],
          ['Choose between two values', 'np.where(a > 5, "big", "small")', ''],
        ],
      },
      {
        title: 'Maths on the whole array',
        rows: [
          ['Arithmetic', 'a * 2   a + b   a ** 2', 'no loop needed'],
          ['Sum, mean, biggest, smallest', 'a.sum()  a.mean()  a.max()  a.min()', ''],
          ['Per column or per row', 'a.sum(axis=0)   a.sum(axis=1)', 'axis=0 down, axis=1 across'],
          ['Spread', 'a.std()   np.median(a)', ''],
          ['Position of the biggest', 'a.argmax()', ''],
          ['Round', 'np.round(a, 2)', ''],
        ],
      },
    ],
  },
  {
    id: 'pandas',
    title: 'Pandas',
    sessions: '17 to 22',
    groups: [
      {
        title: 'Load and look',
        rows: [
          ['Read a CSV file', 'df = pd.read_csv("data.csv")', 'sep=";"  parse_dates=["date"]'],
          ['Read Excel', 'pd.read_excel("a.xlsx", sheet_name="Term 1")', ''],
          ['First and last rows', 'df.head()   df.tail(3)', ''],
          ['Size, types, blanks', 'df.shape   df.info()   df.isna().sum()', ''],
          ['Number summary', 'df.describe()', ''],
          ['Save', 'df.to_csv("out.csv", index=False)', ''],
        ],
      },
      {
        title: 'Select and filter',
        rows: [
          ['One column, several columns', 'df["name"]   df[["name", "city"]]', ''],
          ['Rows that match', 'df[df["age"] > 21]', ''],
          ['Two conditions', 'df[(df["age"] > 21) & (df["city"] == "Delhi")]', '& and, | or, brackets needed'],
          ['By position', 'df.iloc[0:2, 0:2]', 'end not included'],
          ['By label', 'df.loc[df["age"] > 21, ["name"]]', ''],
          ['New column', 'df["total"] = df["maths"] + df["science"]', ''],
          ['If / else column', 'np.where(df["total"] >= 150, "Pass", "Fail")', ''],
        ],
      },
      {
        title: 'Clean',
        rows: [
          ['Count blanks', 'df.isna().sum()', ''],
          ['Fill blanks', 'df["price"].fillna(df["price"].mean())', ''],
          ['Drop rows with blanks', 'df.dropna()', ''],
          ['Drop repeated rows', 'df.drop_duplicates()', ''],
          ['Clean text', 'df["name"].str.strip().str.title()', ''],
          ['Change a type', 'df["age"].astype(int)   pd.to_numeric(s)', ''],
          ['Rename columns', 'df.columns = df.columns.str.lower().str.replace(" ", "_")', ''],
        ],
      },
      {
        title: 'Group, sort, join',
        rows: [
          ['Group and add up', 'df.groupby("dept")["salary"].sum()', 'mean(), count(), max()'],
          ['Several results', 'df.groupby("dept").agg(people=("salary", "count"), avg=("salary", "mean"))', ''],
          ['Pivot table', 'df.pivot_table(index="city", columns="gender", values="marks", aggfunc="mean")', ''],
          ['Count each value', 'df["city"].value_counts(normalize=True)', ''],
          ['Sort', 'df.sort_values("price", ascending=False)', ''],
          ['Stack tables', 'pd.concat([a, b], ignore_index=True)', ''],
          ['Join tables', 'orders.merge(customers, on="cust_id", how="left")', 'inner, left, right, outer'],
        ],
      },
    ],
  },
  {
    id: 'charts',
    title: 'Matplotlib and Seaborn',
    sessions: '23 to 24',
    groups: [
      {
        title: 'Matplotlib: the basic chart',
        rows: [
          ['Start', 'import matplotlib.pyplot as plt', ''],
          ['Line chart', 'plt.plot(x, y, marker="o")', 'change over time'],
          ['Bar chart', 'plt.bar(names, values, color="teal")', 'compare groups'],
          ['Pie chart', 'plt.pie(v, labels=n, autopct="%1.0f%%")', 'few slices only'],
          ['Histogram', 'plt.hist(marks, bins=5)', 'how numbers are spread'],
          ['Scatter plot', 'plt.scatter(hours, marks)', 'two numbers'],
          ['Title and labels', 'plt.title("...")  plt.xlabel("...")  plt.ylabel("...")', 'always add them'],
          ['Legend, grid, show, save', 'plt.legend()  plt.grid()  plt.show()  plt.savefig("c.png", dpi=200)', 'savefig before show'],
        ],
      },
      {
        title: 'Seaborn: from a table',
        rows: [
          ['Start', 'import seaborn as sns', 'sns.set_theme()'],
          ['Box plot', 'sns.boxplot(data=df, x="dept", y="salary")', 'middle line is the median'],
          ['Scatter, coloured by group', 'sns.scatterplot(data=df, x="price", y="rating", hue="category")', ''],
          ['Correlation heatmap', 'sns.heatmap(df.corr(numeric_only=True), annot=True)', '-1 to +1'],
          ['Count of each group', 'sns.countplot(data=df, x="city")', ''],
          ['Average per group', 'sns.barplot(data=df, x="city", y="marks")', ''],
        ],
      },
      {
        title: 'Which chart?',
        rows: [
          ['Change over time', 'line chart', ''],
          ['Compare categories', 'bar chart', 'start the axis at 0'],
          ['Share of a whole (few parts)', 'pie chart', ''],
          ['How one number is spread', 'histogram or box plot', ''],
          ['Link between two numbers', 'scatter plot', 'correlation is not cause'],
        ],
      },
    ],
  },
]
