import tkinter
from tkinter import messagebox
from FeedbackSystem.Page import Page
from FeedbackSystem.Model.User import User

class ResetPassword(Page):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)
        self.title = "Reset Password"
        self.inputs = [
            "Email Address",
            "Phone Number",
            "New Password",
            "Confirm New Password"
        ]
        self.buttons = {
            "Reset Password": lambda:self.process_reset(),
            "Go Back": lambda:self.goto("Login")
        }
        self.populate()


    def process_reset(self):
        if self.anyFieldBlank():
            messagebox.showerror("Incomplete Fields", "Type into all provided fields")
            return

        email = self.getFieldValue("Email Address")
        phone = self.getFieldValue("Phone Number")
        password = self.getFieldValue("New Password")
        confirm = self.getFieldValue("Confirm New Password")

        if password != confirm:
            messagebox.showerror("Passwords don't match", "You have to make sure both field are same")
            return

        user = User.fetchOne(email)

        if user == None:
            messagebox.showerror("No User Found", "That email is not a user... redirecting to Registration Page...")
            self.goto("Register")
            return

        if user.PhoneNumber != phone:
            messagebox.showerror("Phone Number Incorrect", "That email does not use that phone number")
            return

        user.update("Password", password)
        messagebox.showerror("Password Reset!", "Successfully reset password!")
        self.goto("Login")
        return

