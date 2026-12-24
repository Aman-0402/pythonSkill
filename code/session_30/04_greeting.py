# Entry: let the user type
# Save this as greeting.py in the same folder as the other files of this session.

import tkinter as tk

def greet():
    name = name_box.get()                      # read the typed text
    result.config(text="Hello, " + name + "!")

root = tk.Tk()
root.title("Greeting")

tk.Label(root, text="Your name:").pack(pady=(15, 0))
name_box = tk.Entry(root)
name_box.pack(padx=30, pady=5)

tk.Button(root, text="Greet me", command=greet).pack(pady=5)
result = tk.Label(root, text="")
result.pack(pady=(5, 15))

root.mainloop()
