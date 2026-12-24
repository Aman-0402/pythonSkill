# Worked answers for the practice of session 10: Functions
# Show these after the class has tried.

# ==== Exercise 1 ====
# finish evens() so it returns the even numbers of a list, then press Run
def evens(nums):
    # return a new list with only the even numbers
    pass

print(evens([1, 2, 3, 4, 5, 6]))
def evens(nums):
    return [n for n in nums if n % 2 == 0]
print(evens([1, 2, 3, 4, 5, 6]))
