# Your first window
# Save this as first_window.py in the same folder as the other files of this session.

import tkinter as tk      # tk is a short name for the library

root = tk.Tk()            # 1. make the main window
root.title("My first window")
root.geometry("300x150")  # width x height in pixels

root.mainloop()           # 2. keep it open until the user closes it
