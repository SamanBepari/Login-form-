import tkinter
from tkinter import messagebox   # for displaying message box for valid or invalid credentials

window= tkinter.Tk()
window.title("Login form")
window.geometry('340x440')
window.configure(bg='#121212')    # for editing the window frame

frame=tkinter.Frame(bg='#121212')
#Creating widgets

def login():
    username = "johnsmith"    # just for now we usually use a database and connect it using other app like sqllite ect....
    password = "12345"
    if username_entry.get()==username and password_entry.get()==password:
        messagebox.showinfo(title="Login successful",message="You have successfully Logged in.")
    else:
        messagebox.showinfo(title="Error",message="Invalid Login Credentials")

login_label= tkinter.Label(frame, text="Login",bg='#121212',fg='#BB86FC',font=("Arial", 20))
username_label =tkinter.Label(frame, text="Username",bg='#121212',fg="#E0E0E0",font=("Arial", 16))  #font=(font_style,font_size)
username_entry= tkinter.Entry(frame,font=("Arial", 16),bg="#1F1F1F",fg="white",insertbackground="white")
password_entry= tkinter. Entry (frame, show="*",font=("Arial", 16),bg="#1F1F1F",fg="white",insertbackground="white")
password_label =tkinter.Label(frame, text="Password",bg='#121212',fg="#E0E0E0",font=("Arial", 16))
login_button = tkinter.Button(frame, text="Login",bg='#BB86FC',fg="#121212",font=("Arial", 16),command=login,activebackground="#9A67EA")

# Placing widgets on the screen

login_label.grid(row=0, column=0, columnspan=2,sticky='news',pady=35)  # pad y is to add space between login lable and the other widgets by y axis
username_label.grid(row=1, column=0,pady=20)  # you see the space is added between the label and entry as well because they are in the same row 
username_entry.grid( row = 1 ,column=1)
password_label.grid(row=2, column=0,pady=20)
password_entry.grid(row=2, column=1)
login_button.grid(row=3, column=0, columnspan=2,pady=30)

frame.pack()   # using pack because it is more responsive and will send the frame in the center if the tab is being resized

window.mainloop()
