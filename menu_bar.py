from tkinter import *
from tkinter.ttk import *
from time import strftime
root=Tk()
root.title("Menu Bar")
menubar=Menu(root)
file=Menu(menubar, tearoff=0)
menubar.add_cascade(label="File", menu=file)
file.add_command(label="New", command=None)
file.add_command(label="Open", command=None)
file.add_command(label="Save", command=None)
file.add_separator()
file.add_command(label="Exit", command=root.destroy)
edit=Menu(menubar, tearoff=0)
menubar.add_cascade(label="Edit", menu=edit)
edit.add_command(label="Cut", command=None)
edit.add_command(label="Copy", command=None)
edit.add_command(label="Paste", command=None)
edit.add_command(label="Delete", command=None)
edit.add_separator()
edit.add_command(label="Select All", command=None)
edit.add_command(label="Deselect All", command=None)
help=Menu(menubar, tearoff=0)
menubar.add_cascade(label="Help", menu=help)
help.add_command(label="tkhelp", command=None)
help.add_command(label="About", command=None)
help.add_separator()
help.add_command(label="Contact Us", command=None)
root.config(menu=menubar)
bg = PhotoImage(file="clock.png")

# Create label for background image
bg_label = Label(root, image=bg)

# Place image on window
bg_label.place(x=0, y=0, relwidth=1, relheight=1)
def time():
    string=strftime("%H:%M:%S %p")
    label.config(text=string)
    label.after(1000, time)
label=Label(root, font=("ds-digital", 50), background="black", foreground="cyan")
label.pack(anchor="center")
time()

root.mainloop()