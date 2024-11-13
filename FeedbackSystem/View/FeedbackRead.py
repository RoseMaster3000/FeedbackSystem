import tkinter
from FeedbackSystem.Page import Page
from FeedbackSystem.Model.Feedback import Feedback
from FeedbackSystem.Model.User import User

class FeedbackRead(Page):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)
        current_id = self.controller.current_user.id

        self.title = "View Faculty Feedback"

        # Load in paragrpahs based on SQL reviews
        # self.paragraphs DICT<TitleStr:ParagraphStr>
        for review in Feedback.fetchMany(current_id):
            paragraph = str(review)
            self.paragraphs[review.reveiwer.name] = paragraphs

        self.buttons = {
            "exit": lambda:controller.destroy(),
            "logout": lambda:self.goto("Login"),
        }
        self.populate()


    # submit feedback to SQL
    def process_feedback(self):
        return





