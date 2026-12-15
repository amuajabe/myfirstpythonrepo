from tkinter import *
from datetime import datetime

root = Tk()
root.title("Clock")
label = Label(root, font=("Arial", 50), bg="black", fg="cyan")
label.pack(padx=20, pady=20)

def update():
    label.config(text=datetime.now().strftime("%H:%M:%S"))
    label.after(1000, update)

update()
root.mainloop()