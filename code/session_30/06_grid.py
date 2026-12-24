# Layout with grid
# Save this as grid.py in the same folder as the other files of this session.

import tkinter as tk

root = tk.Tk()
root.title("Login")

tk.Label(root, text="User").grid(row=0, column=0, padx=10, pady=5)
tk.Entry(root).grid(row=0, column=1, padx=10)
tk.Label(root, text="Password").grid(row=1, column=0, padx=10, pady=5)
tk.Entry(root, show="*").grid(row=1, column=1, padx=10)   # show="*" hides typing
tk.Button(root, text="Login").grid(row=2, column=0, columnspan=2, pady=10)

root.mainloop()
