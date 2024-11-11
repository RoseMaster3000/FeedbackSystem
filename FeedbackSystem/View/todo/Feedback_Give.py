import tkinter
from tkinter import messagebox
USER_ID = ""


# Function to submit feedback
def submit_feedback():
    feedback_q1 = q1_txt.get()
    feedback_q2 = q2_txt.get()
    feedback_q3 = q3_txt.get()
    feedback_q4 = q4_txt.get()
    feedback_q5 = q5_txt.get()
    rating = rate_var.get()


    if feedback_q1 and feedback_q2 and feedback_q3 and feedback_q4 and feedback_q5 and rating:
        combined_feedback = (
            f"1. {feedback_q1}\n"
            f"2. {feedback_q2}\n"
            f"3. {feedback_q3}\n"
            f"4. {feedback_q4}\n"
            f"5. {feedback_q5}\n"
            f"Rating: {rating}/5"
        )
        mycursor.execute(
            "INSERT INTO feedback (ReveiwerID, ReveiweeID, Clarity, Engagement, Curriculum, Accessiblity, Practical, Rating) VALUES (%s, %s, %s, %s, %s, %s, %s)",
            (USER_ID, feedback_q1, feedback_q2, feedback_q3, feedback_q4, feedback_q5, rating)
        )
        mydb.commit()

        messagebox.showinfo("Feedback Submitted", "All relevant feedback submitted!")
        root.destroy()
        open_faculty_view()  # Open faculty view after submission
    else:
        messagebox.showerror("Incomplete Fields", "Please fill in all feedback questions and select a rating.")



# Student Feedback Page
##############################
# Initial setup
y1 = 50
x1 = 20
x2 = 270
bg_color = "#AED6F1"
button_color = "#D5F5E3"
button_width = 80
root = tkinter.Tk()

root.title("Student Feedback Page")
root.geometry("500x600")
root.configure(bg=bg_color)


def display_feedback_give():
    # UI elements for the feedback questions
    title_label = tkinter.Label(root, text="Student Feedback", bg=bg_color, font=("Arial", 15))
    title_label.place(x=180, y=10)

    # Feedback Question #1
    q1_label = tkinter.Label(root, text="Was the professor clear and easy to understand?", bg=bg_color)
    q1_label.place(x=x1, y=y1)
    q1_txt = tkinter.Entry(root, width=30)
    q1_txt.place(x=x2, y=y1)

    # Feedback Question #2
    q2_label = tkinter.Label(root, text="Did the professor encourage participation\nand questions during the lecture?", bg=bg_color)
    q2_label.place(x=x1, y=2*y1)
    q2_txt = tkinter.Entry(root, width=30)
    q2_txt.place(x=x2, y=2*y1)

    # Feedback Question #3
    q3_label = tkinter.Label(root, text="Were the course materials well-prepared\nand helpful?", bg=bg_color)
    q3_label.place(x=x1, y=3*y1)
    q3_txt = tkinter.Entry(root, width=30)
    q3_txt.place(x=x2, y=3*y1)

    # Feedback Question #4
    q4_label = tkinter.Label(root, text="Was the professor available and approachable\nfor help outside of class?", bg=bg_color)
    q4_label.place(x=x1, y=4*y1)
    q4_txt = tkinter.Entry(root, width=30)
    q4_txt.place(x=x2, y=4*y1)

    # Feedback Question #5
    q5_label = tkinter.Label(root, text="Did the professor provide real-world\nexamples to explain the concepts?", bg=bg_color)
    q5_label.place(x=x1, y=5*y1)
    q5_txt = tkinter.Entry(root, width=30)
    q5_txt.place(x=x2, y=5*y1)

    # Faculty Rating (1-5)
    rate_label = tkinter.Label(root, text="Rate Faculty (1-5)", bg=bg_color)
    rate_label.place(x=x1, y=6*y1 + 10)
    rate_var = tkinter.StringVar()
    rate_var.set(None)  # Default value

    for i in range(1, 6):
        rate_btn = tkinter.Radiobutton(root, text=str(i), variable=rate_var, value=str(i), bg=bg_color)
        rate_btn.place(x=x2 + (i - 1) * 30, y=6*y1 + 10)

    # Submit Button
    submit_btn = tkinter.Button(root, text="Submit", bg=button_color, command=submit_feedback)
    submit_btn.place(x=120, y=7*y1 + 30, width=button_width)

    # View Feedback Button
    view_feedback_btn = tkinter.Button(root, text="View Feedback", bg=button_color, command=open_faculty_view)
    view_feedback_btn.place(x=220, y=7*y1 + 30, width=button_width)

    # Start the application
    root.mainloop()





