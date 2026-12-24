# Example: grade checker
# Save this as grade_checker.py in the same folder as the other files of this session.

import tkinter as tk

def check():
    try:
        marks = int(marks_box.get())          # text -> number
    except ValueError:
        result.config(text="Please type a number")
        return
    if marks >= 90:
        grade = "A"
    elif marks >= 75:
        grade = "B"
    elif marks >= 50:
        grade = "C"
    else:
        grade = "Fail"
    result.config(text="Grade: " + grade)

root = tk.Tk()
root.title("Marks Calculator")

tk.Label(root, text="Enter your marks:").grid(row=0, column=0, padx=10, pady=10)
marks_box = tk.Entry(root)
marks_box.grid(row=0, column=1, padx=10)
tk.Button(root, text="Check grade", command=check).grid(row=1, column=0, columnspan=2, pady=5)
result = tk.Label(root, text="", font=("Arial", 14))
result.grid(row=2, column=0, columnspan=2, pady=10)

root.mainloop()
