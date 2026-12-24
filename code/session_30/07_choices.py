# Checkbutton and Radiobutton
# Save this as choices.py in the same folder as the other files of this session.

import tkinter as tk

root = tk.Tk()
root.title("Order")

newsletter = tk.IntVar()      # 1 if ticked, 0 if not
size = tk.StringVar(value="Medium")

tk.Checkbutton(root, text="Send me the newsletter", variable=newsletter).pack(anchor="w", padx=20, pady=(15, 5))

for choice in ["Small", "Medium", "Large"]:
    tk.Radiobutton(root, text=choice, value=choice, variable=size).pack(anchor="w", padx=20)

def show():
    print(newsletter.get(), size.get())     # for example: 1 Medium

tk.Button(root, text="Order", command=show).pack(pady=15)

root.mainloop()
