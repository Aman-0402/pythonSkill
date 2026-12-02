# Step 6: commands (first test)
# The program should OBEY commands.
# To test it easily, we use a LIST of commands instead of typing them.

marks = {}
commands = ["add", "report", "hello", "quit"]

for command in commands:
    if command == "add":
        marks["Aman"] = [90, 80, 85]
        print("Added Aman")
    elif command == "report":
        print(marks)
    elif command == "quit":
        print("Bye")
        break                          # stop the loop
    else:
        print("Unknown command:", command)
