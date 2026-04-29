from customtkinter import *
from PIL import Image
from tkinter import ttk,messagebox
import database

#Function

def delete_all():
    result = messagebox.askyesno('Confirm','Do yoy really want to delete all the records?')
    if result:
        database.deleteall_records()

def show_all():
    treeview_data()
    searchEntry.delete(0,END)
    searchBox.set('Search By')


def search_employee():
    if searchEntry.get()== '':
        messagebox.showerror('Error','Enter value to search')
    elif searchBox.get() == 'Search By' :
        messagebox.showerror('Error','Please select an option')
    else:
        searched_data = database.search(searchBox.get(),searchEntry.get())
        tree.delete(*tree.get_children())
        for employee in searched_data :
            tree.insert('',END,values = employee)



def delete_employee():
    selected_item = tree.selection()
    if not selected_item:
        messagebox.showerror('Error','Select data to delete')
    else :
        database.delete(idEntry.get()) 
        treeview_data()  
        clear()
        messagebox.showerror('Error','Data is deleted')

def update_employee():
    selected_item = tree.selection()
    if not selected_item:
        messagebox.showerror('Error','Select data to update')
    else :
        database.update(idEntry.get(),nameEntry.get(),phoneEntry.get(),roleBox.get(),genderBox.get(),salaryEntry.get())
        treeview_data()
        clear()
        messagebox.showinfo('Success','Data is updated')

def selection(event):
    selected_item = tree.selection()
    if selected_item :
        row = tree.item(selected_item)['values']
        clear()
        idEntry.insert(0,row[0])
        nameEntry.insert(0,row[1])
        phoneEntry.insert(0,row[2])
        roleBox.set(row[3])
        genderBox.set(row[4])
        salaryEntry.insert(0,row[5])

def clear(value = False):
    if value :
        tree.selection_remove(tree.focus())
    # Clear text entry fields
    idEntry.delete(0, END)
    nameEntry.delete(0, END)
    phoneEntry.delete(0, END)
    salaryEntry.delete(0, END)

    # Reset roleBox and genderBox to placeholder values
    roleBox.set("Select Your Role")
    genderBox.set("Select Gender")



def treeview_data():
   employees =  database.fetch_employee()
   tree.delete(*tree.get_children())
   for employee in employees :
    tree.insert('',END,values=employee)


def add_employee():
    if idEntry.get() == '' or phoneEntry.get() == '' or nameEntry.get() == '' or salaryEntry.get() == '':
        messagebox.showerror('Error','All fiels are required')
    elif database.id_exists(idEntry.get()):
        messagebox.showerror('Error','Id already exists')
    elif not idEntry.get().startswith('EMP'):
        messagebox.showerror('Error',"Invalid Id formate. Use 'EMP' followed by a number(e.g., 'EMP1'.)")
    else:
        database.insert(idEntry.get(),nameEntry.get(),phoneEntry.get(),roleBox.get(),genderBox.get(),salaryEntry.get())
        treeview_data()
        clear()
        messagebox.showinfo('Success','Data is added')


#GUI

window = CTk()

window.geometry('930x580+100+100')

window.resizable (False, False)

window.title('Employee Management System')
window.configure(fg_color="#800080")

logo=CTkImage(Image.open('bg.jpg'),size=(930,158))

logoLabel=CTkLabel(window,image=logo,text='')
logoLabel.grid(row=0,column=0,columnspan = 2)

leftFrame=CTkFrame (window,fg_color="#800080")
leftFrame.grid(row=1,column=0)

idLabel = CTkLabel(leftFrame,text ='Id', font = ('arial',18,'bold'),text_color='white')
idLabel.grid(row = 0, column = 0,padx=20)

idEntry=CTkEntry (leftFrame, font=('arial', 15, 'bold'),width=180)
idEntry.grid(row=0,column=1) 

nameLabel=CTkLabel(leftFrame, text='Name', font=('arial', 18, 'bold'),text_color='white')
nameLabel.grid(row=1,column=0,padx=20,pady = 15 ,sticky = 'w')



# Function to validate name input (only alphabets and spaces allowed)
def validate_name(char):
    return char.isalpha() or char.isspace() or char == ""

# Register validation function
validate_name_command = leftFrame.register(validate_name)

# Name Entry (with input restriction)
nameEntry = CTkEntry(leftFrame, font=('arial', 15, 'bold'), width=180,
                     validate="key", validatecommand=(validate_name_command, '%S'))
nameEntry.grid(row=1, column=1)



phoneLabel=CTkLabel(leftFrame, text='Phone', font=('arial', 18, 'bold'),text_color='white')
phoneLabel.grid(row=2,column=0,padx=20,pady = 15 ,sticky = 'w')


# Function to validate phone input (only digits, max length 10)
def validate_phone(char, current):
    return char.isdigit() and len(current) < 10

# Register the validation function
validate_phone_command = leftFrame.register(validate_phone)

# Phone Entry (only numbers, max length 10)
phoneEntry = CTkEntry(leftFrame, font=('arial', 15, 'bold'), width=180,
                      validate="key", validatecommand=(validate_phone_command, '%S', '%P'))
phoneEntry.grid(row=2, column=1)




roleLabel=CTkLabel(leftFrame, text='Role', font=('arial', 18, 'bold'),text_color='white')
roleLabel.grid(row=3,column=0,padx=20,pady = 15 ,sticky = 'w')
role_option = [
    "Manager",
    "Team Leader",
    "Software Engineer",
    "Data Analyst",
    "Human Resources",
    "Marketing Specialist",
    "Sales Executive",
    "Product Manager",
    "Customer Support",
    "Intern"
]
roleBox = CTkComboBox(leftFrame,values = role_option,width=180,font=('arial', 18, 'bold'),state ='readonly')
roleBox.grid(row = 3, column = 1)
roleBox.set("Select Your Role")

# Gender Label
genderLabel = CTkLabel(leftFrame, text='Gender', font=('arial', 18, 'bold'),text_color='white')
genderLabel.grid(row=4, column=0, padx=20, pady=15, sticky='w')

# Gender Options
gender_option = ["Male", "Female", "Other", "Prefer not to say"]

# Gender ComboBox
genderBox = CTkComboBox(leftFrame, values=gender_option, width=180, font=('arial', 18, 'bold'), state ='readonly')
genderBox.grid(row=4, column=1)
genderBox.set("Select Gender")

# Salary Label
salaryLabel = CTkLabel(leftFrame, text='Salary', font=('arial', 18, 'bold'),text_color='white')
salaryLabel.grid(row=5, column=0, padx=20, pady=15, sticky='w')

# Salary Entry Box
# Function to validate salary input (only numbers and one decimal point)
def validate_salary(char, current):
    # Allow digits and one decimal point
    return char.isdigit() or (char == '.' and '.' not in current)

# Register the validation function
validate_salary_command = leftFrame.register(validate_salary)

# Salary Entry (only numbers and decimal)
salaryEntry = CTkEntry(leftFrame, width=180, font=('arial', 18, 'bold'),
                       validate="key", validatecommand=(validate_salary_command, '%S', '%P'))
salaryEntry.grid(row=5, column=1)



rightFrame=CTkFrame (window)
rightFrame.grid(row=1,column=1)

Search = ['Id','Name','Phone','Role','Gender','Salary']
searchBox = CTkComboBox(rightFrame,values = Search,state ='readonly',)
searchBox.grid(row = 0, column = 0)
searchBox.set('Search by')

searchEntry = CTkEntry(rightFrame)
searchEntry.grid(row=0,column = 1)

searchButton = CTkButton(rightFrame, text='Search', width=100,command=search_employee)
searchButton.grid(row=0, column=2)

showAllButton = CTkButton(rightFrame, text='Show All', width=100,command = show_all)
showAllButton.grid(row=0, column=3, pady = 5)

tree = ttk.Treeview(rightFrame,height=13)
tree.grid(row=1,column = 0,columnspan = 4)

tree['column'] = ('Id','Name','Phone','Role','Gender','Salary')

tree.heading("Id", text="Id")
tree.heading("Name", text="Name")
tree.heading("Phone", text="Phone")
tree.heading("Role", text="Role")
tree.heading("Gender", text="Gender")
tree.heading("Salary", text="Salary")

tree.config(show = 'headings')

tree.column("Id", width=100)
tree.column("Name", width=160)
tree.column("Phone", width=160)
tree.column("Role", width=200)
tree.column("Gender", width=100)
tree.column("Salary", width=140)

style = ttk.Style()
style.configure('Treeview.Heading',font =('areal',18,'bold'))
style.configure('Treeview',font =('areal',15,'bold'),rowheight = 30 , background = '#161C30',foreground = 'white')

scrollbar = ttk.Scrollbar(rightFrame,orient=VERTICAL,command = tree.yview)
scrollbar.grid(row=1,column = 4,sticky='ns')

tree.config(yscrollcommand = scrollbar.set)

buttonFrame = CTkFrame(window,fg_color='#800080')
buttonFrame.grid(row=2,column= 0,columnspan = 2,pady = 10)

# New Employee Button
newButton = CTkButton(buttonFrame, text='New Employee', font=('arial', 15), width=160, corner_radius=15,command = lambda: clear(True))
newButton.grid(row=0, column=0, pady=5, padx=5)

# Add Employee Button
addButton = CTkButton(buttonFrame, text='Add Employee', font=('arial', 15), width=160, corner_radius=15,command=add_employee)
addButton.grid(row=0, column=1, pady=5, padx=5)

# Update Employee Button
updateButton = CTkButton(buttonFrame, text='Update Employee', font=('arial', 15), width=160, corner_radius=15, command=update_employee)
updateButton.grid(row=0, column=2, pady=5, padx=5)

# Delete Employee Button
deleteButton = CTkButton(buttonFrame, text='Delete Employee', font=('arial', 15), width=160, corner_radius=15, command = delete_employee)
deleteButton.grid(row=0, column=3, pady=5, padx=5)

# Delete All Employees Button
deleteAllButton = CTkButton(buttonFrame, text='Delete All', font=('arial', 15), width=160, corner_radius=15,command = delete_all)
deleteAllButton.grid(row=0, column=4, pady=5, padx=5)

treeview_data()

window.bind('<ButtonRelease>',selection)


window.mainloop()