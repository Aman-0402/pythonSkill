# Step 6: ask the user
# input() reads a command from the keyboard.
# while True repeats forever, until the user types quit.

while True:
    command = input("add / report / quit: ").strip().lower()
    if command == "quit":
        print("Bye")
        break
    print("You typed", command)
