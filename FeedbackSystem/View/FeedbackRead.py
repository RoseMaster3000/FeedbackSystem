import tkinter
from FeedbackSystem.Page import Page
from FeedbackSystem.Model.Feedback import Feedback
from FeedbackSystem.Model.User import User

class FeedbackRead(Page):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)
        self.title = "View Faculty Feedback"
        self.buttons = {
            "Logout": lambda: self.goto("Login"),
        }
        self.paragraphs = {
            "No Reveiws": "No reveiws have been written about you."
        }
        self.populate()
 

    # reinit page (now that we know who is logged in)
    def refresh(self):
        currentID = self.controller.current_user.ID
        self.reviews = Feedback.fetchMany(currentID)

        if len(self.reviews) > 0:
            self.displayReview(0)


    def displayReview(self, reveiwNumber):
        if reveiwNumber >= len(self.reviews):
            reveiwNumber = 0
        if reveiwNumber < 0:
            reveiwNumber = len(self.reviews)-1

        self.paragraphs.clear()
        self.paragraphs[f"Reveiw #{reveiwNumber+1}"] = str(self.reviews[reveiwNumber])
        self.buttons = {
            "Next": lambda: self.displayReview(reveiwNumber+1),
            "Previous": lambda: self.displayReview(reveiwNumber-1),
            "Logout": lambda: self.goto("Login"),
        }
        self.populate()

