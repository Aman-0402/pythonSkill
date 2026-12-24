# Label: show text
# Save this as label.py in the same folder as the other files of this session.

import tkinter as tk

root = tk.Tk()
root.title("Welcome")

hello = tk.Label(root, text="Hello, Python learner!", font=("Arial", 16), fg="blue")
hello.pack(padx=30, pady=20)   # pack puts it in the window

root.mainloop()
