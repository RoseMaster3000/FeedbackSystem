import tkinter
from FeedbackSystem.Page import Page
from FeedbackSystem.Model.User import User


class Login(Page):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)

        self.title = "Login"
        self.inputs = [
            "email",
            "password"
        ]
        self.buttons = {
            "login": lambda:self.process_login(),
            "make account": lambda:self.goto("Register"),
            "forgot password": lambda:self.goto("ResetPassword"),
            "exit": lambda:controller.destroy(),
        }

        self.populate()




    # Login Button Action
    def process_login(self):
        self.goto("FeedbackGive")   # student view
        # self.goto(FeedbackRead) # faculty view


        '''
        # get inputted fields
        email = self.getInput("email")
        password = self.getInput("password")
        

        # [GATE 1] Login attempt with blank fileds
        if not (email and password):
            tkinter.messagebox.showerror("Incomplete Fields", "Please enter ID and password.")
            return

        user = User.fetch(email)

        # [GATE 2] User ID was not found in database
        if not user:
            tkinter.messagebox.showerror(
                "Invalid User", "User with that emial does not exist.")
            return

        # [GATE 3] Password is wrong
        if user.password != password:
            tkinter.messagebox.showerror("Incorrect Password", "Retry password!!")
            return
        
        # SUCESSFUL LOGIN
        tkinter.messagebox.showinfo("Login", f"{user.role} Login Successful")
        if user.role=="Student":
            self.goto(FeedbackGive)
        else:
            self.goto(FeedbackRead)
        '''