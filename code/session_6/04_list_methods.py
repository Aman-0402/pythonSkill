# Step 4: List methods
# Session 6: Lists


# ==== List methods ====
# A method is a command that belongs to a list. We write it with a dot: list.method().
# Most list methods change the list itself.

# ---- The first method: sort() ----
nums = [3, 1, 2]
nums.sort()
print(nums)

# ==== Adding: append() ====
# append(x) adds x at the end of the list.

# ---- Example ----
fruits = ["apple", "banana"]
fruits.append("mango")
print(fruits)

# ==== Adding: insert() ====
# insert(i, x) adds x at position i. The other items move along.

# ---- Example ----
fruits = ["apple", "banana"]
fruits.insert(1, "kiwi")
print(fruits)

# ==== Adding: extend() ====
# extend(items) adds every item of another list at the end.

# ---- Example ----
fruits = ["apple", "banana"]
fruits.extend(["grapes", "orange"])
print(fruits)

# ==== Removing: remove() ====
# remove(x) removes the first x it finds.

# ---- Example ----
nums = [10, 20, 30, 20, 40]
nums.remove(20)
print(nums)

# ==== Removing: pop() ====
# pop() removes the last item and gives it back.

# ---- Example ----
nums = [10, 20, 30, 40]
last = nums.pop()
print(last)
print(nums)

# ==== Removing: pop(i) ====
# pop(i) removes the item at position i and gives it back.

# ---- Example ----
nums = [10, 20, 30, 40]
first = nums.pop(0)
print(first)
print(nums)

# ==== Removing: del ====
# del nums[i] removes the item at position i, without giving it back.

# ---- Example ----
nums = [10, 20, 30, 40]
del nums[0]
print(nums)

# ==== Removing: clear() ====
# clear() removes everything.

# ---- Example ----
nums = [10, 20, 30]
nums.clear()
print(nums)

# ==== Searching: index() ====
# index(x) tells you the position of the first x.

# ---- Example ----
colors = ["red", "green", "blue", "green"]
print(colors.index("blue"))

# ==== Searching: count() ====
# count(x) tells you how many times x appears.

# ---- Example ----
colors = ["red", "green", "blue", "green"]
print(colors.count("green"))

# ==== Searching: in ====
# in checks whether a value is in the list. The answer is True or False.

# ---- Example ----
colors = ["red", "green", "blue", "green"]
print("red" in colors)
print("pink" in colors)

# ==== Sorting: sort() ====
# sort() puts the items in order, smallest first.

# ---- Example ----
nums = [5, 2, 9, 1]
nums.sort()
print(nums)

# ==== Sorting: biggest first ====
# Add reverse=True to sort from the biggest down.

# ---- Example ----
nums = [5, 2, 9, 1]
nums.sort(reverse=True)
print(nums)

# ==== Reversing: reverse() ====
# reverse() flips the list around. It does not sort it.

# ---- Example ----
nums = [5, 2, 9, 1]
nums.reverse()
print(nums)

# ==== sorted() gives a new list ====
# sort() changes the list. sorted() leaves the list alone and gives a new sorted list.

# ---- Example ----
nums = [3, 1, 2]
print(sorted(nums))
print(nums)

# ==== len(), min() and max() ====
# These three functions work on a whole list.

# ---- Example ----
marks = [72, 85, 60, 91]
print(len(marks))
print(min(marks))
print(max(marks))

# ==== sum() and the average ====
# sum() adds all the items. The average is the sum divided by the number of items.

# ---- Example ----
marks = [72, 85, 60, 91]
print(sum(marks))
print(sum(marks) / len(marks))

# ==== These methods return None ====
# Important: append, sort, reverse and similar methods change the list and return None.
# Do not write nums = nums.sort().

# ---- Example ----
nums = [3, 1, 2]
result = nums.sort()
print(result)
print(nums)
