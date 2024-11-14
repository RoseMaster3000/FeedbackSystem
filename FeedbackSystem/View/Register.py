import tkinter
from tkinter import messagebox
from FeedbackSystem.Page import Page
from FeedbackSystem.Model.User import User


class Register(Page):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)

        self.title = "Register"
        self.inputs = [
            "employee id",
            "first name",
            "last name",
            "email address",
            "phone number",
            "password",
            "confirm password"
        ]
        self.dropdowns = {
            "role": ["Student", "Faculty"]
        }
        self.buttons = {
            "register": lambda:self.process_registration(),
            "go back": lambda:self.goto("Login"),
            "help": lambda:self.get_help()
        }

        self.populate()


    def get_help(self):
        messagebox.showinfo("Help", "You're an idiot!!\n Talk to IT")


    def process_registration(self):
        # [GATE 1] Make Sure Fields are Filled
        if self.anyFieldBlank():
            messagebox.showerror("Incomplete Fields", "Type into all provided fields")
            return

        # [GATE 2] Make sure password matches
        if self.getFieldValue("password") != self.getFieldValue("confirm password"):
            messagebox.showerror("Passwords don't match", "You have to make sure both passwords are same")
            return

        # [GATE 3] Make Sure Database accepted values
        user = User.create(self.getFieldValues())
        if user==None:
            messagebox.showerror("Database Error", "Something went wrong with the database")
            return

        # Success Confirmation
        messagebox.showinfo("Registration", "Registered Successfully")
        self.controller.current_user = user
        self.goto("Feedback")