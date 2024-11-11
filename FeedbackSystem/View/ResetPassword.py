import tkinter
from FeedbackSystem.Page import Page

class ResetPassword(Page):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)
        self.label = tkinter.Label(self, text="Placeholder View")
        self.label.pack()


        tkinter.Button(
            self,
            text="Go Back",
            command=lambda:self.goto("Login")
        ).pack()

# import tkinter
# from tkinter import messagebox

# # Initial setup
# y1 = 50
# x1 = 50
# x2 = 200
# bg_color = "#AED6F1"
# button_color = "#D5F5E3"
# button_width = 120
# root = None

# def goto_login():
#     root.destroy()
#     import Login

# # Register button click event
# def click_register():
#     email = email_txt.get()
#     phone = phone_txt.get()
#     password = password_txt.get()


#     if password == confirm:
#         if id and first_name and last_name and email and phone and reg_code and password and confirm:
#             import mysql.connector
#             mydb = mysql.connector.connect(
#                 host='localhost',
#                 port=3306,
#                 user='root',
#                 password='123456',
#                 database='Faculty Feedback Management System'
#             )
#             mycursor = mydb.cursor()

#             # Find the User
#             mycursor.execute(
#                 "SELECT * FROM registration WHERE EmailAddress == %s AND PhoneNumber == %s)",
#                 (email, phone)
#             )
#             mycursor.execute(command)
#             user = mycursor.fetchone()

#             # User not found
#             if not user:
#                 messagebox.showerror("User Not Found", "Could not find user with provided email and phone number")
#                 return

#             # update user password
#             mycursor.execute(
#                 "UPDATE registration SET Password = %s WHERE email = %s",
#                 (password, email)
#             )
#             mycursor.execute(command)
#             mydb.commit()

#             # Insert into timesheets
#             command = f"INSERT INTO timesheets(Employee_ID) VALUES ('{id}')"
#             mycursor.execute(command)
#             mydb.commit()

#             messagebox.showinfo("Registration", "Registered Successfully")
#             root.destroy()
#             import HRMS2_login

#         else:
#             messagebox.showerror("Incomplete Fields", "Type into all provided fields")
#     else:
#         messagebox.showerror("Passwords don't match", "You have to make sure both field are same")


# def goto_register():
#     root.destroy()


# def display_reset_password(root):
#     # UI elements
#     title = tkinter.Label(root, text="Reset Password", bg=bg_color, font=("Arial", 15))
#     title.place(x=x2, y=10)


#     email_label = tkinter.Label(root, text="Email Address", bg=bg_color)
#     email_label.place(x=x1, y=1*y1)
#     email_txt = tkinter.Entry(root)
#     email_txt.place(x=x2, y=1*y1)

#     phone_label = tkinter.Label(root, text="Phone Number", bg=bg_color)
#     phone_label.place(x=x1, y=2*y1)
#     phone_txt = tkinter.Entry(root)
#     phone_txt.place(x=x2, y=2*y1)

#     password_label = tkinter.Label(root, text="New Password", bg=bg_color)
#     password_label.place(x=x1, y=3*y1)
#     password_txt = tkinter.Entry(root, show="*")
#     password_txt.place(x=x2, y=3*y1)

#     register_btn = tkinter.Button(root, text="Reset Password", bg=button_color, command=click_register)
#     register_btn.place(x=x1, y=4*y1, width=button_width)

#     cancel_btn = tkinter.Button(root, text="Go Back", bg=button_color, command=goto_login)
#     cancel_btn.place(x=x2, y=4*y1, width=button_width)


#     # Start the application
#     root.mainloop()
