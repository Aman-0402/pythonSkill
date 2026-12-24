# Common mistakes: session 14, Exception Handling

# ==== What is an exception? ====
# Try it: this crashes on purpose
# This fails on purpose. Remove the # signs to see the error.
# print("Before")
# print(10 / 0)
# print("After")

# ==== Reading a traceback ====
# Try it: this crashes on purpose, then read the message
# This fails on purpose. Remove the # signs to see the error.
# def average(numbers):
#     return sum(numbers) / len(numbers)
#
# def report(marks):
#     avg = average(marks)
#     print("Average:", avg)
#
# report([])

# ==== Common mistakes ====
# Work out the output first, then press Run to check
# This fails on purpose. Remove the # signs to see the error.
# try:
#     int("x")
# except Exception:
#     print("general")
# except ValueError:
#     print("specific")
