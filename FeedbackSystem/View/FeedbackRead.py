import tkinter
from FeedbackSystem.Page import Page
from FeedbackSystem.Model.Feedback import Feedback
from FeedbackSystem.Model.User import User

class FeedbackRead(Page):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)
        self.title = "View Faculty Feedback"
        self.buttons = {
            "exit": lambda:controller.destroy(),
            "logout": lambda:self.goto("Login"),
        }
        self.populate()
 

    # reinit page (now that we know who is logged in)
    def refresh(self):
        currentID = self.controller.current_user.ID
        for f in Feedback.fetchMany(currentID):
            self.paragraphs[f"Reveiw #{f.FeedbackID}"] = str(f)
        self.populate()



