// Session 30: Extra: Tkinter Basics
// [question, right answer, [wrong answers], explanation, optional Python that prints the right answer]

export default [
  [`What is Tkinter?`, `Python's built-in library for desktop windows`, [`A chart library`, `A database`, `A web server`], `It comes with Python, so nothing needs installing.`],
  [`Which call keeps a Tkinter window open and waiting for clicks?`, `root.mainloop()`, [`root.open()`, `root.show()`, `root.run_forever()`], `mainloop() goes last in the program.`],
  [`How do we import Tkinter with the usual short name?`, `import tkinter as tk`, [`import tk`, `from python import tkinter`, `import window as tk`], `Then we write tk.Tk(), tk.Label(...) and so on.`],
  [`What does a Label show?`, `Text the user can read but not edit`, [`A box to type in`, `A clickable button`, `A list of choices`], `Use Entry when the user must type.`],
  [`Which is the correct way to run check() when a button is clicked?`, `command=check`, [`command=check()`, `command="check"`, `run=check`], `Brackets would run the function straight away, before any click.`],
  [`Which method reads the text typed in an Entry?`, `.get()`, [`.read()`, `.text()`, `.value`], `entry.get() always returns text.`],
  [`The user types 25 in an Entry. What type does .get() give?`, `A string`, [`An integer`, `A float`, `A list`], `Use int() or float() when you need a number.`],
  [`Which layout method stacks widgets one under another?`, `pack()`, [`grid()`, `stack()`, `place_all()`], `pack() is the quickest for simple windows.`],
  [`Which layout method is best for a form with labels and boxes in columns?`, `grid()`, [`pack()`, `list()`, `table()`], `grid(row=, column=) works like a table.`],
  [`What happens if you mix pack and grid in one window?`, `Tkinter freezes or shows an error`, [`Nothing, it is fine`, `The window is bigger`, `The buttons turn red`], `Pick one layout method per window.`],
  [`How do radio buttons in one group know they belong together?`, `They share the same variable`, [`They have the same colour`, `They are packed side by side`, `They share the same text`], `Only one value of the shared variable can be chosen.`],
  [`Which pop-up call tells the user something with an OK button?`, `messagebox.showinfo`, [`print`, `root.alert`, `Label.popup`], `Import it with: from tkinter import messagebox.`],
  [`A window flashes and closes straight away. What is the likely cause?`, `Missing root.mainloop()`, [`Missing import`, `Too many buttons`, `Wrong font`], `Without mainloop() the program ends at once.`],
]
