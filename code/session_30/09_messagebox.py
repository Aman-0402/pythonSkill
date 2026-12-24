# Message boxes
# Save this as messagebox.py in the same folder as the other files of this session.

import tkinter as tk
from tkinter import messagebox

def save():
    messagebox.showinfo("Saved", "Your marks were saved.")

root = tk.Tk()
tk.Button(root, text="Save", command=save).pack(padx=40, pady=30)
root.mainloop()
