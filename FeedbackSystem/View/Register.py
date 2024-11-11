import tkinter
from tkinter import messagebox

from FeedbackSystem.Page import Page
from FeedbackSystem.Model.User import UserModel


class Register(Page):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)

        self.title = "Login"
        self.inputs = [
            "employee id",
            "first name",
            "last name",
            "email address",
            "phone number"
            "password"
            "confirm password"
        ]
        self.dropdowns = {
            "Role": ["Student", "Faculty"]
        }
        self.buttons = {
            "register": lambda:self.process_registration(),
            "go back": lambda:self.goto("Login")
        }

        self.populate()


    def process_registration(self):
        pass


        # x1 = 10
        # x2 = 125
        # y1 = 50
        # bg_color = "#AED6F1"
        # button_color = "#D5F5E3"
        # button_width = 120

        # # UI elements
        # self.title = tkinter.Label(self, text="Account Registration",
        #                       bg=bg_color, font=("Arial", 15))
        # # self.title.place(x=x2, y=10)
        # self.title.pack()

        # id_label = tkinter.Label(self, text="Employee ID", bg=bg_color).pack()
        # # id_label.place(x=x1, y=y1)
        # id_txt = tkinter.Entry(self).pack()
        # # id_txt.place(x=x2, y=y1)

        # first_label = tkinter.Label(self, text="First Name", bg=bg_color).pack()
        # # first_label.place(x=x1, y=2*y1)
        # first_txt = tkinter.Entry(self).pack()
        # # first_txt.place(x=x2, y=2*y1)

        # last_label = tkinter.Label(self, text="Last Name", bg=bg_color).pack()
        # # last_label.place(x=x1, y=3*y1)
        # last_txt = tkinter.Entry(self).pack()
        # # last_txt.place(x=x2, y=3*y1)

        # email_label = tkinter.Label(self, text="Email Address", bg=bg_color)
        # email_label.place(x=x1, y=4*y1)
        # email_txt = tkinter.Entry(self)
        # email_txt.place(x=x2, y=4*y1)

        # phone_label = tkinter.Label(self, text="Phone Number", bg=bg_color)
        # phone_label.place(x=x1, y=5*y1)
        # phone_txt = tkinter.Entry(self)
        # phone_txt.place(x=x2, y=5*y1)

        # password_label = tkinter.Label(self, text="Password", bg=bg_color)
        # password_label.place(x=x1, y=6*y1)
        # password_txt = tkinter.Entry(self)
        # password_txt.place(x=x2, y=6*y1)

        # confirm_label = tkinter.Label(self, text="Confirm Password", bg=bg_color)
        # confirm_label.place(x=x1, y=7*y1)
        # confirm_txt = tkinter.Entry(self)
        # confirm_txt.place(x=x2, y=7*y1)



        # register_btn = tkinter.Button(
        #     self, text="Register", bg=button_color, command=lambda:self.goto("Register"))
        # register_btn.place(x=x1, y=9*y1, width=button_width)

        # cancel_btn = tkinter.Button(
        #     self, text="Go Back", bg=button_color, command=lambda:self.goto("Login"))
        # cancel_btn.place(x=x2, y=9*y1, width=button_width)





# # PART 1:  Account Setup (Registration)
# import tkinter
# from tkinter import messagebox
# from tkinter import ttk
# from FeedbackSystem import root, clear
# from FeedbackSystem.Login import display_login

# # Initial setup
# y1 = 50
# x1 = 50
# x2 = 200
# bg_color = "#AED6F1"
# button_color = "#D5F5E3"
# button_width = 100




# # Register button click event
# def click_register():
#     id = id_txt.get()
#     first_name = first_txt.get()
#     last_name = last_txt.get()
#     email = email_txt.get()
#     phone = phone_txt.get()
#     password = password_txt.get()
#     confirm = confirm_txt.get()
#     role = role_combobox.get()

#     if password == confirm:
#         if id and first_name and last_name and email and phone and password and confirm:
#             import mysql.connector
#             mydb = mysql.connector.connect(
#                 host='localhost',
#                 port=3306,
#                 user='root',
#                 password='Nuketown_1980',
#                 database='facultyfeedbackmanagementsystem'
#             )
#             mycursor = mydb.cursor()

#             # Insert into registration table
#             try:
#                 mycursor.execute(
#                     "INSERT INTO registration VALUES (%s, %s, %s, %s, %s, %s, %s)",
#                     (id, first_name, last_name, email,
#                      phone, password, role)
#                 )
#                 mydb.commit()

#                 messagebox.showinfo("Registration", "Registered Successfully")
#                 root.destroy()
#                 # import HRMS2_login
#             except:
#                 messagebox.showerror("Database Error",
#                                      "Something went wrong with the database")
#         else:
#             messagebox.showerror("Incomplete Fields",
#                                  "Type into all provided fields")
#     else:
#         messagebox.showerror("Passwords don't match",
#                              "You have to make sure both field are same")

# # Help button click event


# def click_help():
#     messagebox.showinfo("Help", "You're an idiot!!\n Talk to IT")

# def display_registration():
#     clear()

#     # UI elements
#     title = tkinter.Label(root, text="Account Registration",
#                           bg=bg_color, font=("Arial", 15))
#     title.place(x=x2, y=10)

#     id_label = tkinter.Label(root, text="Employee ID", bg=bg_color)
#     id_label.place(x=x1, y=y1)
#     id_txt = tkinter.Entry(root)
#     id_txt.place(x=x2, y=y1)

#     first_label = tkinter.Label(root, text="First Name", bg=bg_color)
#     first_label.place(x=x1, y=2*y1)
#     first_txt = tkinter.Entry(root)
#     first_txt.place(x=x2, y=2*y1)

#     last_label = tkinter.Label(root, text="Last Name", bg=bg_color)
#     last_label.place(x=x1, y=3*y1)
#     last_txt = tkinter.Entry(root)
#     last_txt.place(x=x2, y=3*y1)

#     email_label = tkinter.Label(root, text="Email Address", bg=bg_color)
#     email_label.place(x=x1, y=4*y1)
#     email_txt = tkinter.Entry(root)
#     email_txt.place(x=x2, y=4*y1)

#     phone_label = tkinter.Label(root, text="Phone Number", bg=bg_color)
#     phone_label.place(x=x1, y=5*y1)
#     phone_txt = tkinter.Entry(root)
#     phone_txt.place(x=x2, y=5*y1)

#     password_label = tkinter.Label(root, text="Password", bg=bg_color)
#     password_label.place(x=x1, y=6*y1)
#     password_txt = tkinter.Entry(root)
#     password_txt.place(x=x2, y=6*y1)

#     confirm_label = tkinter.Label(root, text="Confirm Password", bg=bg_color)
#     confirm_label.place(x=x1, y=7*y1)
#     confirm_txt = tkinter.Entry(root)
#     confirm_txt.place(x=x2, y=7*y1)

#     # Role Dropdown Menu
#     role_label = tkinter.Label(root, text="Role", bg=bg_color)
#     role_label.place(x=x1, y=8*y1)

#     # Creating a Combobox for the dropdown
#     role_options = ["Student", "Faculty"]
#     role_combobox = ttk.Combobox(root, values=role_options)
#     role_combobox.place(x=x2, y=8*y1)
#     role_combobox.set("Select Role")  # Default text


#     register_btn = tkinter.Button(
#         root, text="Register", bg=button_color, command=click_register)
#     register_btn.place(x=x1, y=9*y1, width=button_width)

#     cancel_btn = tkinter.Button(
#         root, text="Go Back", bg=button_color, command=display_login)
#     cancel_btn.place(x=x2, y=9*y1, width=button_width)

#     # Start
#     root.mainloop()
