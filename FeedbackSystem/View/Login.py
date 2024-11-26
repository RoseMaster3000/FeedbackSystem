import tkinter
from FeedbackSystem.Page import Page
from FeedbackSystem.Model.User import User


class Login(Page):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)
        controller.current_user = None
        self.title = "Login"
        self.inputs = [
            "email",
            "password"
        ]
        self.buttons = {
            "login": lambda:self.process_login(),
            "make account": lambda:self.goto("Register"),
            "forgot password": lambda:self.goto("ResetPassword"),
            "exit": lambda:controller.destroy()
        }
        self.populate()

    # Login Button Action
    def process_login(self):
        # get inputted fields
        email = self.getFieldValue("email")
        password = self.getFieldValue("password")
        
        # # [BACKDOOR LOGIN FOR DEBUGGING]
        # if email == password == "":
        #     self.controller.current_user = User.fetchOne(4)
        #     self.goto("Feedback")
        #     return

        # [GATE 1] Login attempt with blank fileds
        if self.anyFieldBlank():
            tkinter.messagebox.showerror("Incomplete Fields", "Please enter ID and password.")
            return

        user = User.fetchOne(email)

        # [GATE 2] User ID was not found in database
        if not user:
            tkinter.messagebox.showerror(
                "Invalid User", "User with that emial does not exist.")
            return

        # [GATE 3] Password is wrong
        if user.Password != password:
            tkinter.messagebox.showerror("Incorrect Password", "Retry password!!")
            return
        
        # SUCESSFUL LOGIN
        tkinter.messagebox.showinfo("Login", f"{user.Role} Login Successful")
        self.controller.current_user = user
        self.goto("Feedback")