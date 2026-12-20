from tkinter import *
from tkinter import messagebox

root = Tk()
root.title("virus detected")
root.geometry("200x200")
root.resizable(False, False)
root.config(bg="red")

#function for displaying message box

def msg():
    messagebox.showwarning("virus detected", "virus detected in your system")


#adding button window to widgets
button = Button(root, text="click here to scan your system", command=msg)
button.place(x=(200-button.winfo_reqwidth())/2, y=80)

root.mainloop()