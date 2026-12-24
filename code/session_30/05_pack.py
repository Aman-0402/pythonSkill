# Layout with pack
# Save this as pack.py in the same folder as the other files of this session.

import tkinter as tk

root = tk.Tk()
root.title("Pack")

tk.Label(root, text="First").pack()
tk.Label(root, text="Second").pack()
tk.Button(root, text="Left").pack(side="left", padx=10, pady=10)
tk.Button(root, text="Right").pack(side="left", padx=10, pady=10)

root.mainloop()
