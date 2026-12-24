# Listbox: pick from a list
# Save this as listbox.py in the same folder as the other files of this session.

import tkinter as tk

root = tk.Tk()
root.title("Pick a city")

cities = tk.Listbox(root, height=4)
for city in ["Delhi", "Mumbai", "Pune", "Chennai"]:
    cities.insert("end", city)
cities.pack(padx=30, pady=10)

def show():
    picked = cities.get(cities.curselection())
    label.config(text="You picked " + picked)

tk.Button(root, text="OK", command=show).pack()
label = tk.Label(root, text="")
label.pack(pady=10)

root.mainloop()
