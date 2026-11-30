// Session 8: Dictionaries
// [question, right answer, [wrong answers], explanation, optional Python that prints the right answer]

export default [
  [`What is a dictionary in Python?`, `A collection of key-value pairs`, [`An ordered list of numbers only`, `A collection of unique items with no keys`, `A block of text inside quotes`], `A dictionary stores values that you find by their keys.`],
  [`What does type({}) show?`, `<class 'dict'>`, [`<class 'set'>`, `<class 'list'>`, `<class 'tuple'>`], `Empty curly brackets make a dictionary, not a set.`, `print(type({}))`],
  [`How do you find a value in a dictionary?`, `By its key`, [`By its position number`, `By its length`, `By its type`], `A dictionary looks values up by key, a list by position.`],
  [`What is printed?

d = {"a": 1, "b": 2, "a": 3}
print(d)`, `{'a': 3, 'b': 2}`, [`{'a': 1, 'b': 2}`, `{'a': 1, 'b': 2, 'a': 3}`, `An error`], `A repeated key keeps only the last value.`, `d = {"a": 1, "b": 2, "a": 3}
print(d)`],
  [`What is printed?

d = {"a": 1, "b": 2, "a": 3}
print(len(d))`, `2`, [`3`, `1`, `6`], `The two "a" keys count as one.`, `d = {"a": 1, "b": 2, "a": 3}
print(len(d))`],
  [`What does dict(x=1, y=2) give?`, `{'x': 1, 'y': 2}`, [`{x: 1, y: 2}`, `(x, 1, y, 2)`, `An error`], `dict() with names builds the same dictionary as {"x": 1, "y": 2}.`, `print(dict(x=1, y=2))`],
  [`What does student["age"] give?

student = {"name": "Aman", "age": 20}`, `20`, [`age`, `Aman`, `An error`], `Put the key in square brackets to get its value.`, `student = {"name": "Aman", "age": 20}
print(student["age"])`],
  [`What error appears for student["city"] when the key "city" does not exist?`, `KeyError`, [`IndexError`, `TypeError`, `NameError`], `Reading a missing key gives a KeyError.`],
  [`What does student.get("city") give?

student = {"name": "Aman", "age": 20}`, `None`, [`An error`, `An empty string`, `0`], `get() returns None instead of an error.`, `student = {"name": "Aman"}
print(student.get("city"))`],
  [`What does student.get("city", "Unknown") give?

student = {"name": "Aman", "age": 20}`, `Unknown`, [`None`, `city`, `An error`], `The second argument is the default value.`, `student = {"name": "Aman"}
print(student.get("city", "Unknown"))`],
  [`What does "Aman" in {"name": "Aman"} give?`, `False`, [`True`, `name`, `An error`], `in checks the keys, and "Aman" is a value.`, `print("Aman" in {"name": "Aman"})`],
  [`What does "name" in {"name": "Aman"} give?`, `True`, [`False`, `Aman`, `An error`], `"name" is a key, so in finds it.`, `print("name" in {"name": "Aman"})`],
  [`What is printed?

d = {"a": 1}
d["b"] = 2
print(d)`, `{'a': 1, 'b': 2}`, [`{'a': 1}`, `{'b': 2}`, `An error`], `Assigning to a new key adds a pair.`, `d = {"a": 1}
d["b"] = 2
print(d)`],
  [`What is printed?

d = {"a": 1}
d["a"] = 10
print(d)`, `{'a': 10}`, [`{'a': 1, 'a': 10}`, `{'a': 1}`, `An error`], `Assigning to an existing key changes its value.`, `d = {"a": 1}
d["a"] = 10
print(d)`],
  [`What does d.pop("a") give?

d = {"a": 1, "b": 2}`, `1`, [`a`, `{'b': 2}`, `None`], `pop() removes the key and returns its value.`, `d = {"a": 1, "b": 2}
print(d.pop("a"))`],
  [`What does d.pop("z", "not found") give?

d = {"a": 1}`, `not found`, [`An error`, `None`, `z`], `With a default value there is no error.`, `d = {"a": 1}
print(d.pop("z", "not found"))`],
  [`What does popitem() remove?`, `The last pair added`, [`The first pair`, `A random value`, `Every pair`], `popitem() removes and returns the last (key, value) pair.`],
  [`Which statement removes the key "b" from d?`, `del d["b"]`, [`d.remove("b")`, `d.delete("b")`, `d["b"].clear()`], `del d[key] removes the pair.`],
  [`What does d.clear() do?`, `Removes every pair`, [`Removes only the last pair`, `Deletes the variable d`, `Copies d`], `The dictionary stays but becomes empty.`],
  [`What does list(marks.keys()) give?

marks = {"maths": 90, "science": 85}`, `['maths', 'science']`, [`[90, 85]`, `[('maths', 90), ('science', 85)]`, `['maths', 90]`], `keys() gives the keys.`, `marks = {"maths": 90, "science": 85}
print(list(marks.keys()))`],
  [`What does list(marks.values()) give?

marks = {"maths": 90, "science": 85}`, `[90, 85]`, [`['maths', 'science']`, `[('maths', 90), ('science', 85)]`, `[175]`], `values() gives the values.`, `marks = {"maths": 90, "science": 85}
print(list(marks.values()))`],
  [`What does list(marks.items()) give?

marks = {"maths": 90, "science": 85}`, `[('maths', 90), ('science', 85)]`, [`['maths', 'science']`, `[90, 85]`, `{'maths': 90, 'science': 85}`], `items() gives (key, value) pairs as tuples.`, `marks = {"maths": 90, "science": 85}
print(list(marks.items()))`],
  [`What does sum(marks.values()) give?

marks = {"maths": 90, "science": 85, "english": 78}`, `253`, [`3`, `90`, `175`], `It adds up all the values.`, `marks = {"maths": 90, "science": 85, "english": 78}
print(sum(marks.values()))`],
  [`What does sorted(marks) give?

marks = {"maths": 90, "science": 85, "english": 78}`, `['english', 'maths', 'science']`, [`[78, 85, 90]`, `['maths', 'science', 'english']`, `[('english', 78), ('maths', 90), ('science', 85)]`], `sorted() on a dictionary sorts its keys and gives a list.`, `marks = {"maths": 90, "science": 85, "english": 78}
print(sorted(marks))`],
  [`What does a plain for loop over a dictionary give each time?`, `A key`, [`A value`, `A (key, value) pair`, `An index number`], `Looping goes through the keys. Use items() for both.`],
  [`Which loop gives both the key and the value?`, `for k, v in d.items():`, [`for k, v in d:`, `for k, v in d.keys():`, `for k in d.values():`], `items() gives pairs, and the loop unpacks them.`],
  [`What does students["Ankit"]["city"] read when students is a dictionary of dictionaries?`, `The city of Ankit`, [`The first letter of Ankit`, `The index of the city`, `Nothing, it is an error`], `The first brackets find Ankit's dictionary and the second find the city inside it.`],
  [`What does len(count) give?

count = {'the': 3, 'cat': 1, 'and': 2, 'dog': 1, 'bird': 1}`, `5`, [`8`, `3`, `1`], `It counts the different words, not the total number of words.`, `count = {'the': 3, 'cat': 1, 'and': 2, 'dog': 1, 'bird': 1}
print(len(count))`],
  [`True or false: a dictionary keeps the order in which pairs were added.`, `True`, [`False`], `Dictionaries remember their insertion order.`],
  [`True or false: "x" in d checks the values of d.`, `False`, [`True`], `in checks the keys.`],
  [`Which one would you use for a phone book?`, `A dictionary`, [`A tuple`, `A set`, `A list of numbers`], `You look up a number by a name, which is a key.`],
  [`Which one is best for the unique words in a story?`, `A set`, [`A dictionary`, `A tuple`, `A string`], `A set keeps each item only once.`],
  [`How do you make an empty dictionary?`, `{}`, [`set()`, `[]`, `()`], `{} is an empty dictionary, and set() is an empty set.`],
]
