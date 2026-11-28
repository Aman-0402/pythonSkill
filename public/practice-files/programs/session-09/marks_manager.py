marks = {}

while True:
    command = input("add / report / topper / quit: ").strip().lower()

    if command == "add":
        name = input("Student name: ").strip().title()
        scores = []
        for subject in ("Maths", "Science", "English"):
            score = int(input(subject + " marks: "))
            scores.append(score)
        marks[name] = scores
        print("Saved", name)
    elif command == "report":
        for name, scores in marks.items():
            average = sum(scores) / len(scores)
            result = "Pass" if average >= 40 else "Fail"
            print(f"{name}: {scores} average {average:.1f} {result}")
    elif command == "topper":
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
