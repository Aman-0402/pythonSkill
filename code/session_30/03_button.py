# Button: do something on a click
# Save this as button.py in the same folder as the other files of this session.

import tkinter as tk

def say_hello():
    message.config(text="Hello! You clicked the button.")   # change the label

root = tk.Tk()
root.title("Click me")

message = tk.Label(root, text="Nothing clicked yet")
message.pack(padx=30, pady=10)

tk.Button(root, text="Click me", command=say_hello).pack(pady=10)

root.mainloop()
