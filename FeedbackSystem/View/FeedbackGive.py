import tkinter
from FeedbackSystem.Page import Page
from FeedbackSystem.Model.Feedback import Feedback
from FeedbackSystem.Model.User import User

class FeedbackGive(Page):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)

        facultyUsers = User.fetchAllFaculty()
        self.facultyEmails = {user.EmailAddress:user.ID for user in facultyUsers}

        self.title = "Student Feedback"
        self.inputs = [
            "Was the professor clear and easy to understand?",
            "Did the professor encourage participation\nand questions during the lecture?",
            "Were the course materials well-prepared\nand helpful?",
            "Was the professor available and approachable\nfor help outside of class?",
            "Did the professor provide real-world\nexamples to explain the concepts?",
        ]
        self.dropdowns = {
            "Rate Faculty (1-5)": [1,2,3,4,5],
            "Faculty Member": list(self.facultyEmails.keys())
        }

        self.buttons = {
            "submit": lambda:self.process_feedback(),
            "logout": lambda:self.goto("Login"),
        }

        self.populate()


    # submit feedback to SQL
    def process_feedback(self):
        # [CHECK 1] Feedback with blank fileds
        if self.anyFieldBlank():
            tkinter.messagebox.showerror("Incomplete Fields", "Please fill in all feedback questions and select a rating.")
            return

        form = {}
        RevieweeEmail = self.getFieldValue("Faculty Member")
        form["RevieweeID"] = self.facultyEmails[RevieweeEmail]
        form["ReviewerID"] = self.controller.current_user.ID
        form["Clarity"] = self.getFieldValue("Was the professor clear and easy to understand?")
        form["Engagement"] = self.getFieldValue("Did the professor encourage participation\nand questions during the lecture?")
        form["Curriculum"] = self.getFieldValue("Were the course materials well-prepared\nand helpful?")
        form["Accessiblity"] = self.getFieldValue("Was the professor available and approachable\nfor help outside of class?")
        form["Practicality"] = self.getFieldValue("Did the professor provide real-world\nexamples to explain the concepts?")
        form["Rating"] = self.getFieldValue("Rate Faculty (1-5)")
        feedback = Feedback.create(form)

        # [CHECK 2] Feedback inserted into database
        if feedback == None:
            tkinter.messagebox.showerror("Database Error", "Something when wrong when inserting data.")
            return

        # Feeback successful
        tkinter.messagebox.showinfo("Feedback Submitted", "All relevant feedback submitted!")
        self.goto("FeedbackGive")




