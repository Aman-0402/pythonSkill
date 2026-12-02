# The full program: Student Marks Manager
# All the steps together. Run it and type: add, report, topper, quit.

marks = {}    # name -> list of marks

while True:
    command = input("add / report / topper / quit: ").strip().lower()

    if command == "add":
        # Step 3: save a new student
        name = input("Student name: ").strip().title()
        scores = []
        for subject in ("Maths", "Science", "English"):    # Step 2: the tuple
            score = int(input(subject + " marks: "))
            scores.append(score)
        marks[name] = scores
        print("Saved", name)

    elif command == "report":
        # Step 4: average and pass or fail for everyone
        for name, scores in marks.items():
            average = sum(scores) / len(scores)
            result = "Pass" if average >= 40 else "Fail"
            print(f"{name}: {scores} average {average:.1f} {result}")

    elif command == "topper":
        # Step 5: the student with the biggest total
        best_name = ""
        best = -1
        for name, scores in marks.items():
            if sum(scores) > best:
                best = sum(scores)
                best_name = name
        if marks:
            print("Topper:", best_name, best)
        else:
            print("No students yet")

    elif command == "quit":
        print("Bye")
        break

    else:
        print("Unknown command")
