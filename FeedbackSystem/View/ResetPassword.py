import tkinter
from FeedbackSystem.Page import Page

class ResetPassword(Page):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)
        self.title = "Reset Password"
        self.inputs = [
            "Email Address",
            "First Name",
            "Last Name",
            "New Password",
            "Confirm New Password"
        ]
        self.buttons = {
            "Reset Password": lambda:self.process_reset(),
            "Go Back": lambda:self.goto("Login")
        }
        self.populate()


    def process_reset():
        pass
        # email = email_txt.get()
        # phone = phone_txt.get()
        # password = password_txt.get()
        # if password == confirm:
        #     if id and first_name and last_name and email and phone and reg_code and password and confirm:
        #         import mysql.connector
        #         mydb = mysql.connector.connect(
        #             host='localhost',
        #             port=3306,
        #             user='root',
        #             password='123456',
        #             database='Faculty Feedback Management System'
        #         )
        #         mycursor = mydb.cursor()

        #         # Find the User
        #         mycursor.execute(
        #             "SELECT * FROM registration WHERE EmailAddress == %s AND PhoneNumber == %s)",
        #             (email, phone)
        #         )
        #         mycursor.execute(command)
        #         user = mycursor.fetchone()

        #         # User not found
        #         if not user:
        #             messagebox.showerror("User Not Found", "Could not find user with provided email and phone number")
        #             return

        #         # update user password
        #         mycursor.execute(
        #             "UPDATE registration SET Password = %s WHERE email = %s",
        #             (password, email)
        #         )
        #         mycursor.execute(command)
        #         mydb.commit()

        #         # Insert into timesheets
        #         command = f"INSERT INTO timesheets(Employee_ID) VALUES ('{id}')"
        #         mycursor.execute(command)
        #         mydb.commit()

        #         messagebox.showinfo("Registration", "Registered Successfully")
        #         root.destroy()
        #         import HRMS2_login

        #     else:
        #         messagebox.showerror("Incomplete Fields", "Type into all provided fields")
        # else:
        #     messagebox.showerror("Passwords don't match", "You have to make sure both field are same")





