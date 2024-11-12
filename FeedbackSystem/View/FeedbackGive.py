import tkinter
from FeedbackSystem.Page import Page
from FeedbackSystem.Model.Feedback import Feedback
from FeedbackSystem.Model.User import User

class FeedbackGive(Page):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)

        self.title = "Student Feedback"
        self.inputs = [
            "Was the professor clear and easy to understand?",
            "Did the professor encourage participation\nand questions during the lecture?",
            "Were the course materials well-prepared\nand helpful?",
            "Was the professor available and approachable\nfor help outside of class?",
            "Did the professor provide real-world\nexamples to explain the concepts?",
        ]
        self.dropdowns = {
            "Rate Faculty (1-5)": [1,2,3,4,5]
        }
        self.buttons = {
            "submit": lambda:self.process_feedback(),
            "exit": lambda:controller.destroy(),
        }

        self.populate()


    # submit feedback to SQL
    def process_feedback(self):
        return

        # feedback_q1 = self.getInput("Was the professor clear and easy to understand?")
        # feedback_q2 = self.getInput("Did the professor encourage participation\nand questions during the lecture?")
        # feedback_q3 = self.getInput("Were the course materials well-prepared\nand helpful?")
        # feedback_q4 = self.getInput("Was the professor available and approachable\nfor help outside of class?")
        # feedback_q5 = self.getInput("Did the professor provide real-world\nexamples to explain the concepts?")
        # rating = self.getInput("Rate Faculty (1-5)")


        # if feedback_q1 and feedback_q2 and feedback_q3 and feedback_q4 and feedback_q5 and rating:
        #     combined_feedback = (
        #         f"1. {feedback_q1}\n"
        #         f"2. {feedback_q2}\n"
        #         f"3. {feedback_q3}\n"
        #         f"4. {feedback_q4}\n"
        #         f"5. {feedback_q5}\n"
        #         f"Rating: {rating}/5"
        #     )
        #     mycursor.execute(
        #         "INSERT INTO feedback (ReveiwerID, ReveiweeID, Clarity, Engagement, Curriculum, Accessiblity, Practical, Rating) VALUES (%s, %s, %s, %s, %s, %s, %s)",
        #         (USER_ID, feedback_q1, feedback_q2, feedback_q3, feedback_q4, feedback_q5, rating)
        #     )
        #     mydb.commit()

        #     messagebox.showinfo("Feedback Submitted", "All relevant feedback submitted!")
        #     root.destroy()
        #     open_faculty_view()  # Open faculty view after submission
        # else:
        #     messagebox.showerror("Incomplete Fields", "Please fill in all feedback questions and select a rating.")



