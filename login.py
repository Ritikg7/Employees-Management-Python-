from customtkinter import *
import os
from PIL  import Image
from tkinter import messagebox

def login():
    if usernameEntry.get() == '' or passwordEntry.get()== '' :
        messagebox.showerror('Error','All fiels are required')
    elif usernameEntry.get() == 'RRR' and passwordEntry.get() =='123':
        messagebox.showinfo('Success','Login is Successful')
        root.destroy()
        import ems
    else:
         messagebox.showerror('Error','Wrong credentials')


root = CTk()
root.geometry('930x478')
root.resizable(0,0)
root.title('login page')
def resource_path(relative_path):
    try:
        # Get path for PyInstaller (exe) or fallback to script path
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)

root = CTk()

image_path = resource_path('image1.jpg')
image = CTkImage(Image.open(image_path), size=(930, 478))
imageLabel = CTkLabel(root, image=image, text='')
imageLabel.pack()
imageLabel.place(x=0,y=0)
headinglabel = CTkLabel(root, text='Employee Management System', text_color='#00008B', bg_color='#800080', font=('Goudy Old Style', 20, 'bold'))
headinglabel.place(x=20,y=100)

usernameEntry = CTkEntry(root,placeholder_text='Enter Your Username',width = 180)
usernameEntry.place(x=50,y=150)

passwordEntry = CTkEntry(root,placeholder_text='Enter Your Password',width = 180, show = '*')
passwordEntry.place(x=50,y=200)

loginButton = CTkButton(root,text='Login',cursor ='hand2',command = login)
loginButton.place(x=70,y=250)

root.mainloop()