# Builds the practice files students download: public/practice-files/ and one zip of everything.
#
# usage (from the project root):   python scripts/practice-files.py
# needs:                           pandas, numpy, openpyxl (and node, to read the programs out of src/content.ts)
#
# The data here is the same data the lessons type into their code boxes, so a student's own computer gives the same
# answers as the website. The programs are copied from the lessons, never rewritten, so they cannot drift apart.
# It also writes src/practice-list.json, the list shown on the website's Practice files page.
import json
import shutil
import subprocess
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'public' / 'practice-files'
ZIP_NAME = 'python-practice-files.zip'
ZIP_DATE = (2026, 1, 1, 0, 0, 0)  # a fixed date, so rebuilding gives the same zip

files = []  # (group, path, sessions, what it is)


def add(group, path, sessions, what):
    files.append({'group': group, 'path': path, 'sessions': sessions, 'what': what})


def write(path, text):
    full = OUT / path
    full.parent.mkdir(parents=True, exist_ok=True)
    full.write_text(text, encoding='utf-8', newline='\n')


def csv(df, path):
    full = OUT / path
    full.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(full, index=False, lineterminator='\n')


# ---------- the online shop data from lessons 26 to 29, read from the lesson itself so it can never differ ----------
lessons = json.loads(subprocess.run(
    ['node', '--no-warnings', '--experimental-strip-types', '-e',
     "import('./src/content.ts').then((m) => process.stdout.write(JSON.stringify(m.lessons)))"],
    cwd=ROOT, capture_output=True, encoding='utf-8', check=True).stdout)


def blocks(session):
    return [b for s in lessons[session - 1]['sections'] for b in s['blocks'] if b['type'] == 'code']


def program(session, label):
    return next(b['code'] for b in blocks(session) if b.get('label', '').startswith(label)).rstrip() + '\n'


shop = next(b['code'] for b in blocks(25) if 'def make_orders' in b['code']).split('orders = make_orders()')[0]
clean = next(b['code'] for b in blocks(26) if 'def clean_orders' in b['code'])
clean = clean[clean.index('def clean_orders'):clean.index('raw_orders = make_orders()')]
space = {}
exec(shop + '\n' + clean, space)
orders_raw = space['make_orders']()
orders_clean = space['clean_orders'](orders_raw)

if OUT.exists():
    shutil.rmtree(OUT)
OUT.mkdir(parents=True)

# ---------- pandas ----------
csv(pd.DataFrame({
    'name': ['Aman', 'Ankit', 'Neha', 'Rohit', 'Priya', 'Sana'],
    'city': ['Delhi', 'Mumbai', 'Delhi', 'Pune', 'Mumbai', 'Pune'],
    'age': [20, 22, 21, 23, 20, 22],
    'maths': [85, 90, 78, 92, 66, np.nan],
    'science': [78, 88, np.nan, 95, 70, 81],
}).astype({'maths': 'Int64', 'science': 'Int64'}), 'pandas/students.csv')
add('Pandas', 'pandas/students.csv', '17 to 19', '6 students with two blank marks: read_csv, head, info, describe, filters')

write('pandas/marks_semicolon.csv', 'name;maths\nAman;85\nAnkit;90\nNeha;78\n')
add('Pandas', 'pandas/marks_semicolon.csv', '18', 'values split by semicolons: use sep=";"')
write('pandas/marks_no_header.csv', 'Aman,85\nAnkit,90\nNeha,78\n')
add('Pandas', 'pandas/marks_no_header.csv', '18', 'no title line: use header=None and names=[...]')
write('pandas/marks_tab.tsv', 'name\tmaths\nAman\t85\nAnkit\t90\nNeha\t78\n')
add('Pandas', 'pandas/marks_tab.tsv', '18', 'values split by tabs: use sep="\\t"')
write('pandas/marks_with_dash.csv', 'name,maths\nAman,85\nAnkit,-\nNeha,NA\n')
add('Pandas', 'pandas/marks_with_dash.csv', '18', 'a dash for a missing value: use na_values=["-"]')
write('pandas/joined_dates.csv', 'name,joined\nAman,2024-01-15\nAnkit,2023-11-30\nNeha,2024-03-02\n')
add('Pandas', 'pandas/joined_dates.csv', '18, 20', 'a date column: use parse_dates=["joined"]')

with pd.ExcelWriter(OUT / 'pandas/marks.xlsx') as writer:
    pd.DataFrame({'name': ['Aman', 'Ankit', 'Neha', 'Rohit'], 'maths': [85, 90, 78, 92], 'science': [78, 88, 70, 95]}).to_excel(writer, sheet_name='Term 1', index=False)
    pd.DataFrame({'name': ['Aman', 'Ankit', 'Neha', 'Rohit'], 'maths': [90, 95, 82, 89], 'science': [80, 91, 74, 97]}).to_excel(writer, sheet_name='Term 2', index=False)
add('Pandas', 'pandas/marks.xlsx', '18', 'an Excel file with two sheets, Term 1 and Term 2')

csv(pd.DataFrame({
    'Student Name': ['Aman', 'ankit ', 'Neha', 'Aman', 'ROHIT', 'Priya', 'Sana', 'Neha'],
    'City': [' delhi', 'Mumbai', 'DELHI', ' delhi', 'pune', 'Mumbai', None, 'DELHI'],
    'Age': ['20', '22', '21', '20', '23', '20', '22', '21'],
    'Maths': [85, 90, np.nan, 85, 92, 66, np.nan, np.nan],
    'Science': [78, 88, 70, 78, 95, 70, 81, 70],
}), 'pandas/students_messy.csv')
add('Pandas', 'pandas/students_messy.csv', '20', 'the messy table to clean: blanks, repeats, spaces, mixed capitals')

csv(pd.DataFrame({
    'name': ['Aman', 'Ankit', 'Neha', 'Rohit', 'Priya', 'Sana', 'Kabir', 'Isha'],
    'city': ['Delhi', 'Mumbai', 'Delhi', 'Pune', 'Mumbai', 'Pune', 'Delhi', 'Mumbai'],
    'gender': ['M', 'M', 'F', 'M', 'F', 'F', 'M', 'F'],
    'maths': [85, 90, 78, 92, 66, 74, 81, 95],
    'science': [78, 88, 70, 95, 70, 81, 79, 91],
}), 'pandas/class_students.csv')
add('Pandas', 'pandas/class_students.csv', '19, 21', '8 clean students: groupby, agg, pivot_table')

sales = pd.DataFrame({
    'month': ['Jan', 'Jan', 'Jan', 'Feb', 'Feb', 'Feb', 'Mar', 'Mar', 'Mar'],
    'item': ['pen', 'book', 'bag'] * 3,
    'qty': [10, 2, 1, 15, 3, 2, 12, 4, 1],
    'price': [5, 350, 800] * 3,
})
csv(sales, 'pandas/sales.csv')
add('Pandas', 'pandas/sales.csv', '21', 'three months of sales for the sales summary')

csv(pd.DataFrame({'id': [1, 2, 3, 4], 'name': ['Aman', 'Ankit', 'Neha', 'Rohit'], 'city': ['Delhi', 'Mumbai', 'Delhi', 'Pune']}), 'pandas/merge_students.csv')
add('Pandas', 'pandas/merge_students.csv', '22', 'the left table for merge')
csv(pd.DataFrame({'id': [1, 2, 3, 5], 'maths': [85, 90, 78, 60]}), 'pandas/merge_marks.csv')
add('Pandas', 'pandas/merge_marks.csv', '22', 'the right table for merge; ids 4 and 5 do not match')
csv(pd.DataFrame({'id': [1, 1, 2, 2, 2], 'test': ['T1', 'T2', 'T1', 'T2', 'T3'], 'score': [80, 90, 70, 75, 95]}), 'pandas/merge_tests.csv')
add('Pandas', 'pandas/merge_tests.csv', '22', 'one student, many tests: a one-to-many merge')
csv(pd.DataFrame({'item': ['pen', 'book'], 'qty': [10, 2]}), 'pandas/sales_jan.csv')
add('Pandas', 'pandas/sales_jan.csv', '22', 'stack this with sales_feb.csv using concat')
csv(pd.DataFrame({'item': ['pen', 'bag'], 'qty': [15, 1]}), 'pandas/sales_feb.csv')
add('Pandas', 'pandas/sales_feb.csv', '22', 'stack this with sales_jan.csv using concat')

# ---------- charts ----------
csv(pd.DataFrame({
    'month': ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'],
    'pens': [40, 45, 38, 50, 55, 60],
    'books': [20, 25, 30, 28, 35, 40],
    'bags': [10, 8, 12, 15, 11, 18],
}), 'charts/monthly_sales.csv')
add('Charts', 'charts/monthly_sales.csv', '23', 'six months of sales: line, bar and pie charts')

rng = np.random.default_rng(7)
n = 60
hours = rng.uniform(1, 8, n).round(1)
study = pd.DataFrame({'city': rng.choice(['Delhi', 'Mumbai', 'Pune'], n), 'gender': rng.choice(['F', 'M'], n), 'hours': hours, 'absent': rng.integers(0, 10, n)})
study['marks'] = (35 + hours * 6 - study['absent'] * 1.5 + rng.normal(0, 6, n)).clip(0, 100).round(0).astype(int)
csv(study, 'charts/study_hours.csv')
add('Charts', 'charts/study_hours.csv', '23, 24', '60 students from the Seaborn lesson: box plot, scatter plot, heatmap, correlation')

# ---------- file handling (session 13 and 14) ----------
write('file-handling/marks.csv', 'name,maths,science\nAman,85,78\nAnkit,90,88\nNeha,78,70\n')
add('File handling', 'file-handling/marks.csv', '13, 17', 'read it with the csv module, then with pandas')
write('file-handling/people.csv', 'name,age,city\nAman,20,Delhi\nNeha,21,Pune\n')
add('File handling', 'file-handling/people.csv', '13', 'a CSV to read with csv.DictReader')
write('file-handling/marks.txt', 'Aman 85\nAnkit 90\nNeha 78\nRohit 92\n')
add('File handling', 'file-handling/marks.txt', '13', 'one student per line: split each line')
write('file-handling/poem.txt', 'Twinkle twinkle little star\nHow I wonder what you are\nUp above the world so high\nLike a diamond in the sky\n')
add('File handling', 'file-handling/poem.txt', '13', 'count the lines and the words')
write('file-handling/todo.txt', 'buy milk\nfinish homework\ncall a friend\n')
add('File handling', 'file-handling/todo.txt', '13', 'the list used by todo.py')
write('file-handling/scores.txt', '85\n90\nabsent\n78\n')
add('File handling', 'file-handling/scores.txt', '14', 'one bad line on purpose: catch the ValueError')

# ---------- programs that need your own computer ----------
programs = [
    ('session-02/ask_name.py', 2, 'Run this one in VS Code or a terminal', 0, 'uses input()'),
    ('session-02/add_numbers.py', 2, 'Run this one in VS Code or a terminal', 1, 'uses input() and int()'),
    ('session-02/age_next_year.py', 2, 'Run this one in VS Code or a terminal', 2, 'uses input() and int()'),
    ('session-04/check_age.py', 4, 'Run this one in VS Code or a terminal', 0, 'uses input() with if'),
    ('session-05/password.py', 5, 'Run this one in VS Code or a terminal', 0, 'a while loop with input()'),
]
for path, session, label, nth, what in programs:
    code = [b['code'] for b in blocks(session) if b.get('label', '').startswith(label)][nth].rstrip() + '\n'
    write(f'programs/{path}', code)
    add('Programs', f'programs/{path}', str(session), what)
for path, session, label, what in [
    ('session-09/marks_manager.py', 9, 'marks_manager.py', 'the marks manager project'),
    ('session-10/read_number.py', 10, 'read_number.py', 'a function that keeps asking until the input is valid'),
    ('session-12/shapes.py', 12, 'File 1: shapes.py', 'your own module'),
    ('session-12/main.py', 12, 'File 2: main.py', 'imports shapes.py from the same folder'),
    ('session-12/my_project/main.py', 12, 'main.py', 'imports from the tools package'),
    ('session-13/todo.py', 13, 'todo.py', 'a to-do list saved in todo.txt'),
    ('session-14/safe_input.py', 14, 'safe_input.py', 'input() made safe with try and except'),
]:
    try:
        text = program(session, label)
    except StopIteration:  # the slide with this program was cut from the lesson: keep the copy already published
        text = subprocess.run(['git', 'show', f'HEAD:public/practice-files/programs/{path}'], cwd=ROOT, capture_output=True, encoding='utf-8', check=True).stdout
    write(f'programs/{path}', text)
    add('Programs', f'programs/{path}', str(session), what)
write('programs/session-12/my_project/tools/__init__.py', '')
write('programs/session-12/my_project/tools/maths.py', 'def double(x):\n    return x * 2\n')
add('Programs', 'programs/session-12/my_project/tools/maths.py', '12', 'a module inside the tools package')
write('programs/session-12/my_project/tools/text.py', 'def shout(text):\n    return text.upper() + "!"\n')
add('Programs', 'programs/session-12/my_project/tools/text.py', '12', 'a module inside the tools package')

# ---------- capstone ----------
csv(orders_raw, 'capstone/data/raw/orders.csv')
add('Capstone', 'capstone/data/raw/orders.csv', '25 to 28', 'the messy online shop orders, 308 rows. Never edit this one by hand')
csv(orders_clean, 'capstone/data/clean/orders_clean.csv')
add('Capstone', 'capstone/data/clean/orders_clean.csv', '26 to 28', 'the same orders after clean_orders, 298 rows, to check your own result')
write('capstone/requirements.txt', 'pandas\nnumpy\nmatplotlib\nseaborn\nopenpyxl\nnotebook\n')
add('Capstone', 'capstone/requirements.txt', '28', 'install everything with: pip install -r requirements.txt')
write('capstone/README.md', next(b['code'] for b in blocks(28) if b.get('label', '').startswith('README.md')).rstrip() + '\n')
add('Capstone', 'capstone/README.md', '28', 'a README template to fill in')


def md(*lines):
    return {'cell_type': 'markdown', 'metadata': {}, 'source': [l + '\n' for l in lines[:-1]] + [lines[-1]]}


def code(text):
    lines = text.strip('\n').split('\n')
    return {'cell_type': 'code', 'execution_count': None, 'metadata': {}, 'outputs': [], 'source': [l + '\n' for l in lines[:-1]] + [lines[-1]]}


notebook = {
    'nbformat': 4, 'nbformat_minor': 5,
    'metadata': {'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}, 'language_info': {'name': 'python'}},
    'cells': [
        md('# Project title', '', 'Your name, the date.', '', '**Summary:** write your three main findings here last of all.'),
        md('## Questions', '', '1. Which category earns the most money, and is it also the most ordered?', '2. Which city brings the most revenue?', '3. How does revenue change month by month?', '4. Do discounts change how much people buy, or how happy they are?', '5. How do customers pay?'),
        md('## Data', '', 'Source, licence, and what each column means (the data dictionary).'),
        md('## Imports and settings'),
        code('import numpy as np\nimport pandas as pd\nimport matplotlib.pyplot as plt\nimport seaborn as sns\n\nsns.set_theme()'),
        md('## Load and first look', '', 'Write down every problem you find.'),
        code('raw_orders = pd.read_csv("data/raw/orders.csv", parse_dates=["date"])\nprint(raw_orders.shape)\nraw_orders.info()\nraw_orders.head()'),
        code('print(raw_orders.isna().sum())\nprint("duplicate rows:", raw_orders.duplicated().sum())\nprint(raw_orders["city"].value_counts())\nraw_orders.describe().round(1)'),
        md('## Cleaning', '', '| Problem | Decision | Why |', '|---------|----------|-----|', '| 8 repeated rows | drop them | the same order counted twice |', '| write the rest | | |'),
        code(clean.strip() + '\n\norders = clean_orders(raw_orders)\nprint("rows before:", len(raw_orders), "after:", len(orders))'),
        code('def check(df):\n    assert df["order_id"].is_unique, "repeated order ids"\n    assert df["qty"].between(1, 20).all(), "qty out of range"\n    assert df["payment"].notna().all(), "blank payment"\n    print("all checks passed")\n\ncheck(orders)'),
        md('## Analysis', '', '### Question 1: which category earns the most?'),
        code('cat = orders.groupby("category").agg(orders=("order_id", "count"), revenue=("amount", "sum")).sort_values("revenue", ascending=False)\ncat["revenue"].plot(kind="bar", title="Revenue by category")\nplt.ylabel("Rupees")\nplt.show()\ncat'),
        md('Write one sentence with a number. Then add a section for each of your other questions.'),
        md('## Conclusions', '', '**Key insights:** what you found, why it matters, what to do.', '', '**Limits:** what this analysis cannot tell you.', '', '**Next steps:** what you would do next.'),
    ],
}
write('capstone/notebook.ipynb', json.dumps(notebook, indent=1) + '\n')
add('Capstone', 'capstone/notebook.ipynb', '26 to 28', 'a starter notebook in the layout from session 28')

# ---------- Kaggle-style datasets (made up, seeded, so everyone gets the same file) ----------
def kg_students():
    rng = np.random.default_rng(101)
    n = 1000
    prep = rng.choice(['completed', 'none'], n, p=[0.36, 0.64])
    base = rng.normal(66, 14, n) + np.where(prep == 'completed', 5, 0)
    lunch = rng.choice(['standard', 'free/reduced'], n, p=[0.65, 0.35])
    base = base - np.where(lunch == 'free/reduced', 6, 0)
    df = pd.DataFrame({
        'student_id': np.arange(1, n + 1),
        'gender': rng.choice(['female', 'male'], n),
        'group': rng.choice(list('ABCDE'), n, p=[0.09, 0.19, 0.32, 0.26, 0.14]),
        'parent_education': rng.choice(["high school", "some college", "associate's degree", "bachelor's degree", "master's degree"], n, p=[0.2, 0.23, 0.22, 0.23, 0.12]),
        'lunch': lunch, 'test_prep': prep,
        'math': np.clip(base + rng.normal(0, 6, n), 0, 100).round(),
        'reading': np.clip(base + 4 + rng.normal(0, 7, n), 0, 100).round(),
        'writing': np.clip(base + 3 + rng.normal(0, 7, n), 0, 100).round(),
    })
    for col in ['math', 'reading', 'writing']:
        df.loc[rng.choice(n, 12, replace=False), col] = np.nan
    df = pd.concat([df, df.sample(6, random_state=1)], ignore_index=True)  # 6 repeated rows
    return df


def kg_superstore():
    rng = np.random.default_rng(102)
    n = 1500
    cats = {'Furniture': ['Chairs', 'Tables', 'Bookcases'], 'Technology': ['Phones', 'Accessories', 'Printers'], 'Office Supplies': ['Paper', 'Binders', 'Pens']}
    cat = rng.choice(list(cats), n, p=[0.25, 0.3, 0.45])
    sub = [rng.choice(cats[c]) for c in cat]
    region_city = {'North': ['Delhi', 'Chandigarh', 'Jaipur'], 'South': ['Chennai', 'Bengaluru', 'Hyderabad'], 'East': ['Kolkata', 'Patna', 'Bhubaneswar'], 'West': ['Mumbai', 'Pune', 'Ahmedabad']}
    region = rng.choice(list(region_city), n)
    city = [rng.choice(region_city[r]) for r in region]
    price = {'Furniture': 9000, 'Technology': 14000, 'Office Supplies': 600}
    qty = rng.integers(1, 8, n)
    disc = rng.choice([0, 0, 0, 0.05, 0.1, 0.2, 0.3], n)
    sales = np.array([price[c] for c in cat]) * qty * (1 - disc) * rng.uniform(0.6, 1.4, n)
    margin = rng.normal(0.14, 0.12, n) - disc * 0.5
    df = pd.DataFrame({
        'order_id': [f'ORD-{i:05d}' for i in range(1, n + 1)],
        'order_date': (pd.Timestamp('2025-01-01') + pd.to_timedelta(rng.integers(0, 365, n), unit='D')).strftime('%Y-%m-%d'),
        'ship_mode': rng.choice(['Standard', 'Second Class', 'First Class', 'Same Day'], n, p=[0.6, 0.2, 0.15, 0.05]),
        'segment': rng.choice(['Consumer', 'Corporate', 'Home Office'], n, p=[0.52, 0.30, 0.18]),
        'region': region, 'city': city, 'category': cat, 'sub_category': sub,
        'sales': sales.round(2), 'quantity': qty, 'discount': disc, 'profit': (sales * margin).round(2),
    })
    df = df.sort_values('order_date', kind='stable').reset_index(drop=True)
    df.loc[rng.choice(n, 20, replace=False), 'city'] = np.nan
    df.loc[rng.choice(n, 15, replace=False), 'discount'] = np.nan
    return df


def kg_hr():
    rng = np.random.default_rng(103)
    n = 600
    dept = rng.choice(['Sales', 'IT', 'HR', 'Finance', 'Operations'], n, p=[0.28, 0.27, 0.1, 0.12, 0.23])
    level = rng.choice(['Junior', 'Mid', 'Senior', 'Manager'], n, p=[0.35, 0.35, 0.2, 0.1])
    lv = pd.Series(level).map({'Junior': 0, 'Mid': 1, 'Senior': 2, 'Manager': 3}).to_numpy()
    years = np.clip(rng.gamma(2.2, 2.0, n) + lv, 0, 25).round(1)
    salary = (300000 + lv * 350000 + years * 25000 + pd.Series(dept).map({'IT': 150000, 'Finance': 80000, 'Sales': 0, 'HR': -30000, 'Operations': -20000}).to_numpy() + rng.normal(0, 60000, n)).round(-2)
    rating = rng.choice([1, 2, 3, 4, 5], n, p=[0.05, 0.12, 0.38, 0.3, 0.15])
    left = np.where(rng.random(n) < 0.08 + (rating <= 2) * 0.18 + (years < 1.5) * 0.08, 'Yes', 'No')
    df = pd.DataFrame({
        'emp_id': [f'E{i:04d}' for i in range(1, n + 1)], 'department': dept, 'job_level': level,
        'gender': rng.choice(['Female', 'Male'], n, p=[0.44, 0.56]), 'age': np.clip(22 + years + rng.normal(4, 4, n), 21, 60).round().astype(int),
        'city': rng.choice(['Delhi', 'Mumbai', 'Bengaluru', 'Pune', 'Chennai'], n), 'years_at_company': years,
        'salary': salary, 'performance_rating': rating, 'left_company': left,
    })
    df.loc[rng.choice(n, 18, replace=False), 'salary'] = np.nan
    df.loc[rng.choice(n, 10, replace=False), 'performance_rating'] = np.nan
    return df


def kg_houses():
    rng = np.random.default_rng(104)
    n = 800
    city = rng.choice(['Mumbai', 'Delhi', 'Bengaluru', 'Pune', 'Hyderabad', 'Chennai'], n)
    per = pd.Series(city).map({'Mumbai': 16000, 'Delhi': 11000, 'Bengaluru': 8500, 'Pune': 7000, 'Hyderabad': 6500, 'Chennai': 6200}).to_numpy()
    area = rng.integers(450, 2600, n)
    bed = np.clip((area / 600 + rng.normal(0, 0.5, n)).round(), 1, 5).astype(int)
    age = rng.integers(0, 30, n)
    furn = rng.choice(['Unfurnished', 'Semi-furnished', 'Furnished'], n, p=[0.4, 0.4, 0.2])
    price = area * per * (1 - age * 0.008) * pd.Series(furn).map({'Unfurnished': 1, 'Semi-furnished': 1.05, 'Furnished': 1.12}).to_numpy() * rng.normal(1, 0.08, n) / 100000
    df = pd.DataFrame({'house_id': np.arange(1, n + 1), 'city': city, 'area_sqft': area, 'bedrooms': bed,
                       'bathrooms': np.clip(bed - rng.integers(0, 2, n), 1, 5), 'age_years': age, 'furnishing': furn, 'price_lakh': price.round(1)})
    df.loc[rng.choice(n, 14, replace=False), 'age_years'] = np.nan
    return df


def kg_movies():
    rng = np.random.default_rng(105)
    n = 700
    genre = rng.choice(['Drama', 'Action', 'Comedy', 'Thriller', 'Romance', 'Horror'], n, p=[0.28, 0.2, 0.18, 0.14, 0.12, 0.08])
    budget = np.clip(rng.lognormal(3.0, 0.8, n), 2, 400).round(1)
    rating = np.clip(rng.normal(6.2, 1.0, n) + np.where(genre == 'Drama', 0.3, 0) - np.where(genre == 'Horror', 0.4, 0), 1.5, 9.5).round(1)
    df = pd.DataFrame({
        'movie_id': np.arange(1, n + 1), 'title': [f'Movie {i:03d}' for i in range(1, n + 1)], 'genre': genre,
        'year': rng.integers(2005, 2026, n), 'runtime_min': np.clip(rng.normal(128, 22, n), 80, 210).round().astype(int),
        'budget_crore': budget, 'rating': rating, 'votes': (rng.lognormal(8.5, 1.1, n) * (rating / 6)).round().astype(int),
    })
    df['box_office_crore'] = (budget * rng.lognormal(0.35, 0.7, n) * (rating / 6) ** 2).round(1)
    df.loc[rng.choice(n, 25, replace=False), 'rating'] = np.nan
    df.loc[rng.choice(n, 30, replace=False), 'budget_crore'] = np.nan
    return df


KAGGLE = [
    ('students_performance', kg_students, 'Student exam scores (1006 rows, with blanks and 6 repeated rows)', 'A school wants to know what helps students score higher.',
     [('18', 'Load the file. Print shape, info, head and describe. Which columns have blanks?'),
      ('19', 'Filter: students with math above 90; female students with test_prep completed; the top 10 writing scores.'),
      ('20', 'Clean: drop the repeated rows, fill each blank score with the column median, and check with isna().sum().'),
      ('21', 'Group: average score by test_prep, by lunch and by parent_education. Which group scores highest?'),
      ('23', 'Chart: a histogram of math scores and a bar chart of the average score by test_prep.'),
      ('24', 'Seaborn: a box plot of math by group, and a heatmap of corr() for the three scores.'),
      ('25', 'EDA: write 5 findings. Does test preparation help? Does lunch type matter?')]),
    ('superstore_sales', kg_superstore, 'A shop\'s orders for one year (1500 rows, blank cities and discounts)', 'A shop owner wants to know where the money and the losses are.',
     [('18', 'Load it with parse_dates=["order_date"]. Check info and the blanks.'),
      ('19', 'Filter: Technology orders with a discount above 0.1; orders with a negative profit.'),
      ('20', 'Clean: fill blank discounts with 0 and drop rows with no city. Add a "month" column.'),
      ('21', 'Group: total sales and profit by category, by region and by month.'),
      ('22', 'Make a small table of regions with a manager name and merge it onto the orders.'),
      ('23', 'Chart: monthly sales as a line chart, and sales by category as a bar chart.'),
      ('24', 'Seaborn: a scatter plot of discount against profit. Do bigger discounts lose money?'),
      ('25', 'EDA: write 5 findings and 2 actions for the owner.')]),
    ('employee_hr', kg_hr, 'Company staff records (600 rows, blank salaries and ratings)', 'HR wants to understand pay and why people leave.',
     [('18', 'Load it and look: shape, info, describe. How many people left the company?'),
      ('19', 'Filter: IT staff with salary above 1 million; Managers with a rating of 4 or more.'),
      ('20', 'Clean: fill blank salaries with the median of the job_level, fill blank ratings with 3.'),
      ('21', 'Group: average salary by department and job_level (pivot_table). Percentage who left by department.'),
      ('23', 'Chart: a bar chart of average salary by department, and a histogram of age.'),
      ('24', 'Seaborn: box plot of salary by job_level; scatter of years_at_company against salary.'),
      ('25', 'EDA: which factors go with leaving? Write 5 findings.')]),
    ('house_prices', kg_houses, 'House listings in six cities (800 rows, a few blank ages)', 'A buyer wants to know what makes a house expensive.',
     [('18', 'Load it and look at shape, info and describe.'),
      ('19', 'Filter: houses in Pune under 60 lakh; furnished houses with 3 or more bedrooms.'),
      ('20', 'Clean: fill blank age_years with the median. Add price_per_sqft = price_lakh * 100000 / area_sqft.'),
      ('21', 'Group: average price and price_per_sqft by city and by furnishing.'),
      ('23', 'Chart: a scatter plot of area_sqft against price_lakh, and average price by city as a bar chart.'),
      ('24', 'Seaborn: heatmap of corr(numeric_only=True). Which column links most with price?'),
      ('25', 'EDA: write 5 findings. What would you tell a buyer on a budget?')]),
    ('movies_ratings', kg_movies, 'Films with budget and earnings (700 rows, blank ratings and budgets)', 'A studio wants to know what makes a film rate well and earn well.',
     [('18', 'Load it and look. How many films per genre (value_counts)?'),
      ('19', 'Filter: Drama films after 2015 with a rating above 7; the 10 highest box_office_crore.'),
      ('20', 'Clean: drop rows with no rating; fill blank budgets with the genre median.'),
      ('21', 'Group: average rating and total box office by genre and by year.'),
      ('23', 'Chart: films released per year (line), average rating by genre (bar).'),
      ('24', 'Seaborn: scatter of budget against box office coloured by genre; box plot of rating by genre.'),
      ('25', 'EDA: does a bigger budget mean a better film? Write 5 findings.')]),
]

KAGGLE_COLUMNS = {
    'students_performance': {'student_id': 'running number', 'gender': 'female or male', 'group': 'ethnic group code A to E', 'parent_education': 'highest education of the parents', 'lunch': 'standard or free/reduced', 'test_prep': 'completed the preparation course or none', 'math, reading, writing': 'scores out of 100'},
    'superstore_sales': {'order_id': 'order number', 'order_date': 'date of the order (2025)', 'ship_mode': 'delivery speed', 'segment': 'type of customer', 'region, city': 'where it was sent', 'category, sub_category': 'what was sold', 'sales': 'amount in rupees', 'quantity': 'units bought', 'discount': 'share taken off, 0.1 is 10 percent', 'profit': 'profit in rupees, negative is a loss'},
    'employee_hr': {'emp_id': 'employee number', 'department, job_level, city': 'where and at what level they work', 'gender, age': 'about the person', 'years_at_company': 'years since joining', 'salary': 'yearly salary in rupees', 'performance_rating': '1 (poor) to 5 (excellent)', 'left_company': 'Yes if the person left'},
    'house_prices': {'house_id': 'listing number', 'city': 'city of the house', 'area_sqft': 'size in square feet', 'bedrooms, bathrooms': 'counts', 'age_years': 'age of the building', 'furnishing': 'Unfurnished, Semi-furnished or Furnished', 'price_lakh': 'price in lakh rupees'},
    'movies_ratings': {'movie_id, title': 'identifiers (titles are made up)', 'genre': 'main genre', 'year': 'release year', 'runtime_min': 'length in minutes', 'budget_crore': 'cost to make, in crore rupees', 'rating': 'audience rating out of 10', 'votes': 'number of ratings', 'box_office_crore': 'earnings in crore rupees'},
}

def kg_weather():
    rng = np.random.default_rng(106)
    days = pd.date_range('2025-01-01', '2025-12-31')
    rows = []
    for city, mean, amp, rain in [('Delhi', 25, 11, 0.9), ('Mumbai', 28, 3.5, 2.6), ('Bengaluru', 24, 3, 1.4)]:
        doy = np.arange(len(days))
        temp = mean + amp * np.sin((doy - 100) / 365 * 2 * np.pi) + rng.normal(0, 1.6, len(days))
        monsoon = ((doy > 165) & (doy < 270)).astype(float)
        mm = np.where(rng.random(len(days)) < 0.08 + monsoon * 0.5 * rain / 2.6, rng.exponential(12 * rain, len(days)), 0)
        rows.append(pd.DataFrame({'date': days.strftime('%Y-%m-%d'), 'city': city, 'temp_c': temp.round(1),
                                  'humidity': np.clip(45 + monsoon * 30 + rain * 4 + rng.normal(0, 9, len(days)), 15, 100).round(),
                                  'rain_mm': mm.round(1), 'wind_kmph': np.clip(rng.normal(11, 4, len(days)), 0, 40).round(1)}))
    df = pd.concat(rows, ignore_index=True)
    df.loc[rng.choice(len(df), 25, replace=False), 'temp_c'] = np.nan
    df.loc[rng.choice(len(df), 20, replace=False), 'humidity'] = np.nan
    return df


def kg_cricket():
    rng = np.random.default_rng(107)
    n = 400
    role = rng.choice(['Batter', 'All-rounder', 'Wicketkeeper', 'Bowler'], n, p=[0.4, 0.25, 0.1, 0.25])
    skill = pd.Series(role).map({'Batter': 1.0, 'Wicketkeeper': 0.85, 'All-rounder': 0.7, 'Bowler': 0.3}).to_numpy()
    matches = rng.integers(5, 220, n)
    innings = np.maximum(1, (matches * rng.uniform(0.6, 0.95, n)).round()).astype(int)
    avg = np.clip(rng.normal(30, 8, n) * skill + 4, 3, 60)
    runs = (avg * innings * rng.uniform(0.7, 0.95, n)).round().astype(int)
    sr = np.clip(rng.normal(125, 18, n) - (1 - skill) * 20, 60, 200)
    balls = (runs / sr * 100).round().astype(int) + 1
    df = pd.DataFrame({'player': [f'Player {i:03d}' for i in range(1, n + 1)], 'team': rng.choice(['MI', 'CSK', 'RCB', 'KKR', 'DC', 'SRH', 'RR', 'PBKS'], n),
                       'role': role, 'matches': matches, 'innings': innings, 'runs': runs, 'balls_faced': balls,
                       'fours': (runs * rng.uniform(0.07, 0.12, n)).round().astype(int), 'sixes': (runs * rng.uniform(0.01, 0.06, n) * (sr / 125)).round().astype(int)})
    df['strike_rate'] = (df['runs'] / df['balls_faced'] * 100).round(1)
    df.loc[rng.choice(n, 12, replace=False), 'balls_faced'] = np.nan
    return df


def kg_telecom():
    rng = np.random.default_rng(108)
    n = 1000
    contract = rng.choice(['Month-to-month', 'One year', 'Two year'], n, p=[0.55, 0.25, 0.2])
    tenure = np.where(contract == 'Month-to-month', rng.integers(1, 40, n), rng.integers(6, 72, n))
    internet = rng.choice(['DSL', 'Fiber optic', 'No'], n, p=[0.35, 0.45, 0.2])
    monthly = (np.where(internet == 'Fiber optic', 90, np.where(internet == 'DSL', 55, 20)) + rng.normal(0, 8, n)).round(2)
    churn_p = 0.08 + (contract == 'Month-to-month') * 0.3 + (internet == 'Fiber optic') * 0.07 - np.minimum(tenure, 48) / 48 * 0.12
    df = pd.DataFrame({'customer_id': [f'C{i:05d}' for i in range(1, n + 1)], 'gender': rng.choice(['Female', 'Male'], n),
                       'senior_citizen': rng.choice(['Yes', 'No'], n, p=[0.16, 0.84]), 'tenure_months': tenure, 'contract': contract,
                       'internet_service': internet, 'payment_method': rng.choice(['UPI', 'Credit card', 'Bank transfer', 'Cash'], n),
                       'monthly_charges': monthly, 'total_charges': (monthly * tenure).round(2), 'churn': np.where(rng.random(n) < churn_p, 'Yes', 'No')})
    df.loc[rng.choice(n, 11, replace=False), 'total_charges'] = np.nan
    return df


KAGGLE += [
    ('weather_daily', kg_weather, 'A year of daily weather for three cities (1095 rows, some blank readings)', 'A travel site wants to know the best month to visit each city.',
     [('18', 'Load it with parse_dates=["date"]. Check info and the blanks.'),
      ('19', 'Filter: days above 40 degrees; rainy days (rain_mm above 0) in Mumbai.'),
      ('20', 'Clean: fill blank temperatures with the average of that city. Add a "month" column.'),
      ('21', 'Group: average temperature and total rain by city and by month.'),
      ('23', 'Chart: monthly average temperature of the three cities as three lines; total rain by month as bars.'),
      ('24', 'Seaborn: box plot of temp_c by city; heatmap of corr() between temperature, humidity and rain.'),
      ('25', 'EDA: write 5 findings. Which month is best to visit each city?')]),
    ('cricket_batting', kg_cricket, 'Batting records of 400 made-up players (blank balls_faced)', 'A team wants to find its most valuable batters.',
     [('18', 'Load it and look. How many players per role and per team?'),
      ('19', 'Filter: players with more than 3000 runs; the 10 highest strike_rate among players with 1000+ runs.'),
      ('20', 'Clean: fill blank balls_faced using runs / strike_rate * 100. Add an "average" column = runs / innings.'),
      ('21', 'Group: total runs and mean strike_rate by team and by role.'),
      ('23', 'Chart: a bar chart of total runs by team; a histogram of strike_rate.'),
      ('24', 'Seaborn: scatter of average against strike_rate coloured by role; box plot of runs by role.'),
      ('25', 'EDA: who are the top 5 batters and why? Write 5 findings.')]),
    ('telecom_churn', kg_telecom, 'Phone and internet customers (1000 rows, a few blank total_charges)', 'A telecom company wants to know why customers leave (churn).',
     [('18', 'Load it and look. What share of customers churned (value_counts with normalize=True)?'),
      ('19', 'Filter: month-to-month customers with fiber optic; customers with tenure above 60 months.'),
      ('20', 'Clean: fill blank total_charges with monthly_charges * tenure_months. Add a "churned" column of 1 and 0.'),
      ('21', 'Group: churn rate by contract, by internet_service and by payment_method.'),
      ('23', 'Chart: a bar chart of churn rate by contract; a histogram of tenure_months.'),
      ('24', 'Seaborn: box plot of monthly_charges by churn; countplot of contract with hue="churn".'),
      ('25', 'EDA: which customers are most likely to leave? Write 5 findings and 2 actions.')]),
]
KAGGLE_COLUMNS.update({
    'weather_daily': {'date': 'the day (2025)', 'city': 'Delhi, Mumbai or Bengaluru', 'temp_c': 'average temperature in degrees Celsius', 'humidity': 'percent', 'rain_mm': 'rain that day in millimetres', 'wind_kmph': 'wind speed'},
    'cricket_batting': {'player, team, role': 'who they are (names are made up)', 'matches, innings': 'how many they played', 'runs, balls_faced': 'total runs and balls faced', 'fours, sixes': 'boundaries hit', 'strike_rate': 'runs per 100 balls'},
    'telecom_churn': {'customer_id': 'customer number', 'gender, senior_citizen': 'about the person', 'tenure_months': 'months as a customer', 'contract': 'Month-to-month, One year or Two year', 'internet_service': 'DSL, Fiber optic or No', 'payment_method': 'how they pay', 'monthly_charges, total_charges': 'bills in rupees', 'churn': 'Yes if the customer left'},
})

for name, make, title, story, steps in KAGGLE:
    df = make()
    csv(df, f'kaggle-datasets/{name}/{name}.csv')
    cols = '\n'.join(f'- `{c}`: {d}' for c, d in KAGGLE_COLUMNS[name].items())
    todo = '\n'.join(f'{i}. **Session {s}.** {t}' for i, (s, t) in enumerate(steps, 1))
    write(f'kaggle-datasets/{name}/STEPS.md',
          f'# {name}\n\n{title}.\n\n**Story:** {story}\n\n'
          '> This is a practice dataset made up for this course, in the style of the data sets on Kaggle. The numbers are not real. '
          'Real files from kaggle.com work exactly the same way.\n\n'
          f'## What is in the file\n\n{cols}\n\n'
          f'## Work step by step\n\nOpen a new notebook in the same folder as `{name}.csv`. Do one step after each session, and write one sentence under every result.\n\n{todo}\n\n'
          '## Finish\n\nWrite a short report: the question, three findings with a chart each, the limits, and what you would do next (session 28).\n')
    add('Kaggle datasets', f'kaggle-datasets/{name}/{name}.csv', '18 to 28', f'{title}. {story}')
    add('Kaggle datasets', f'kaggle-datasets/{name}/STEPS.md', '18 to 28', f'the step-by-step tasks and the column list for {name}')

# ---------- the guide, the website's list, and the zip ----------
lines = ['PYTHON PRACTICE FILES', '=====================', '',
         'Keep each folder together. A script finds a file only when both are in the same folder,',
         'or when you give the full path. Install what you need once:',
         '    pip install pandas numpy matplotlib seaborn openpyxl notebook', '']
for group in dict.fromkeys(f['group'] for f in files):
    lines += [group.upper(), '-' * len(group)]
    lines += [f"{f['path']}  (session {f['sessions']}): {f['what']}" for f in files if f['group'] == group]
    lines.append('')
write('README.txt', '\n'.join(lines))

zip_path = OUT / ZIP_NAME
with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as z:
    for p in sorted(OUT.rglob('*')):
        if p.is_file() and p != zip_path:
            info = zipfile.ZipInfo(str(Path('python-practice-files') / p.relative_to(OUT)).replace('\\', '/'), ZIP_DATE)
            info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, p.read_bytes())

for f in files:
    f['bytes'] = (OUT / f['path']).stat().st_size
    if f['path'].endswith('.xlsx'):  # a browser cannot read Excel by itself, so the website's viewer gets the cells here
        sheets = pd.read_excel(OUT / f['path'], sheet_name=None)
        f['sheets'] = {name: [list(df.columns)] + df.astype(object).where(df.notna(), None).values.tolist() for name, df in sheets.items()}
(ROOT / 'src' / 'practice-list.json').write_text(json.dumps({'zip': ZIP_NAME, 'zipBytes': zip_path.stat().st_size, 'files': files}, indent=1) + '\n', encoding='utf-8', newline='\n')
print(f'{len(files)} files listed, zip {zip_path.stat().st_size / 1024:.0f} KB')
