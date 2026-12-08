// Session 11: Advanced Functions
// [question, right answer, [wrong answers], explanation, optional Python that prints the right answer]

export default [
  [`What is a default argument?`, `A value a parameter uses when the caller leaves it out`, [`A value that cannot be changed`, `The first argument of every function`, `A value that is always printed`], `A parameter with a default becomes optional.`],
  [`What is printed?

def welcome(name, greeting="Hello"):
    return greeting + ", " + name
print(welcome("Aman"))`, `Hello, Aman`, [`Aman, Hello`, `Hello Aman`, `An error`], `The default greeting is used.`, `def welcome(name, greeting="Hello"):
    return greeting + ", " + name
print(welcome("Aman"))`],
  [`Which definition is correct?`, `def f(a, b=1):`, [`def f(a=1, b):`, `def f(=1, b):`, `def f(a, b=):`], `Parameters with a default must come after those without one.`],
  [`What does book(author="Ankit", title="Data Tricks") show the benefit of?`, `The order of keyword arguments does not matter`, [`Keyword arguments must be in order`, `Parameters must be strings`, `The function runs faster`], `Named arguments are matched by name, not by position.`],
  [`Which call is a SyntaxError for this function?

def book(title, author):
    print(title, "by", author)`, `book(title="Python", "Aman")`, [`book("Python", author="Aman")`, `book(author="Aman", title="Python")`, `book("Python", "Aman")`], `A positional argument cannot follow a keyword argument.`],
  [`What is args inside the function for this call?

def total(*args):
    return sum(args)

total(1, 2, 3)`, `The tuple (1, 2, 3)`, [`The list [1, 2, 3]`, `The number 6`, `The dictionary {1, 2, 3}`], `A single star collects extra positional arguments into a tuple.`],
  [`What is printed?

def total(*args):
    return sum(args)
print(total(10, 20, 30, 40))`, `100`, [`10`, `40`, `An error`], `All four arguments are collected and added.`, `def total(*args):
    return sum(args)
print(total(10, 20, 30, 40))`],
  [`What is others for this call?

def show(first, *others):
    return others

show(1, 2, 3)`, `(2, 3)`, [`(1, 2, 3)`, `[2, 3]`, `2`], `first takes 1 and others collects the rest into a tuple.`, `def show(first, *others):
    return others
print(show(1, 2, 3))`],
  [`What is printed?

def profile(**kwargs):
    return kwargs
print(profile(name="Aman", age=20))`, `{'name': 'Aman', 'age': 20}`, [`('Aman', 20)`, `['name', 'age']`, `Nothing, it is an error`], `A double star collects extra keyword arguments into a dictionary.`, `def profile(**kwargs):
    return kwargs
print(profile(name="Aman", age=20))`],
  [`What type is kwargs inside a function written with **kwargs?`, `A dictionary`, [`A tuple`, `A list`, `A string`], `The double star collects the keyword arguments into a dictionary.`],
  [`Can a function be stored in a variable?`, `Yes, a function is a value like any other`, [`No, only numbers and strings can`, `Only lambda functions can`, `Only built-in functions can`], `say = shout makes say another name for the same function.`],
  [`Why do we write apply(shout, "hi") and not apply(shout(), "hi")?`, `shout() would call it right away, but we want to pass the function itself`, [`The brackets are not allowed in a call`, `apply needs a string`, `shout() would return a function`], `Without brackets you pass the function, and with brackets you pass its result.`],
  [`What is printed?

def apply(func, value):
    return func(value)
print(apply(len, "python"))`, `6`, [`python`, `len`, `An error`], `func is len, so func("python") is len("python").`, `def apply(func, value):
    return func(value)
print(apply(len, "python"))`],
  [`What is a lambda?`, `A small nameless function written in one line`, [`A kind of loop`, `A way to import a module`, `A function that cannot take arguments`], `The pattern is lambda parameters: expression.`],
  [`What does (lambda n: n * n)(6) give?`, `36`, [`6`, `12`, `lambda`], `The lambda squares its argument.`, `print((lambda n: n * n)(6))`],
  [`What does sorted(["banana", "kiwi", "apple", "fig"], key=len) give?`, `['fig', 'kiwi', 'apple', 'banana']`, [`['apple', 'banana', 'fig', 'kiwi']`, `['banana', 'apple', 'kiwi', 'fig']`, `[3, 4, 5, 6]`], `key=len sorts by the length of each word.`, `print(sorted(["banana", "kiwi", "apple", "fig"], key=len))`],
  [`What does max(["banana", "kiwi", "fig"], key=len) give?`, `banana`, [`kiwi`, `fig`, `6`], `banana is the longest word.`, `print(max(["banana", "kiwi", "fig"], key=len))`],
  [`What does map(function, items) do?`, `Applies the function to every item`, [`Keeps only some items`, `Sorts the items`, `Adds all the items`], `map gives the result of the function for each item.`],
  [`What does list(map(lambda n: n * n, [1, 2, 3, 4])) give?`, `[1, 4, 9, 16]`, [`[2, 4, 6, 8]`, `30`, `[1, 2, 3, 4]`], `Each number is squared.`, `print(list(map(lambda n: n * n, [1, 2, 3, 4])))`],
  [`What does list(map(str, [1, 2, 3])) give?`, `['1', '2', '3']`, [`[1, 2, 3]`, `'123'`, `An error`], `str is applied to every item.`, `print(list(map(str, [1, 2, 3])))`],
  [`Why is list() put around map(...)?`, `map gives a map object, and list() shows its values`, [`map needs it to run`, `list() sorts the result`, `It is only a habit`], `Printing map(...) shows an object, not the values.`],
  [`What does list(map(abs, [-1, 2, -3])) give?`, `[1, 2, 3]`, [`[-1, 2, -3]`, `[1, -2, 3]`, `6`], `abs is applied to every item.`, `print(list(map(abs, [-1, 2, -3])))`],
  [`What does filter(function, items) do?`, `Keeps only the items for which the function is True`, [`Changes every item`, `Removes the first item`, `Counts the items`], `The function must answer True or False for each item.`],
  [`What does list(filter(lambda n: n % 2 == 0, [1, 2, 3, 4, 5, 6])) give?`, `[2, 4, 6]`, [`[1, 3, 5]`, `[1, 2, 3, 4, 5, 6]`, `[True, False]`], `It keeps the even numbers.`, `print(list(filter(lambda n: n % 2 == 0, [1, 2, 3, 4, 5, 6])))`],
  [`What does list(filter(None, ["apple", "", "kiwi", ""])) give?`, `['apple', 'kiwi']`, [`['', '']`, `['apple', '', 'kiwi', '']`, `An error`], `filter(None, items) removes every falsy item, such as an empty string.`, `print(list(filter(None, ["apple", "", "kiwi", ""])))`],
  [`What is printed?

marks = {"Aman": 85, "Ankit": 42}
passed = list(filter(lambda name: marks[name] >= 50, marks))
print(passed)`, `['Aman']`, [`['Ankit']`, `[85]`, `['Aman', 'Ankit']`], `Looping over a dictionary gives its keys; only Aman has 50 or more.`, `marks = {"Aman": 85, "Ankit": 42}
passed = list(filter(lambda name: marks[name] >= 50, marks))
print(passed)`],
  [`What does list(map(lambda n: n * n, filter(lambda n: n % 2 == 0, [1, 2, 3, 4, 5, 6]))) give?`, `[4, 16, 36]`, [`[1, 9, 25]`, `[1, 4, 9, 16, 25, 36]`, `[2, 4, 6]`], `It filters the even numbers first, then squares them.`, `print(list(map(lambda n: n * n, filter(lambda n: n % 2 == 0, [1, 2, 3, 4, 5, 6]))))`],
  [`What is wrong with map(f(), items)?`, `f() calls the function, but map needs the function itself`, [`Nothing, it is correct`, `map needs a lambda`, `items must be a tuple`], `Write map(f, items), without brackets after f.`],
]
