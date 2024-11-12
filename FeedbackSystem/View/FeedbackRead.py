import tkinter
from tkinter import messagebox
USER_ID = ""

# Function to open the Faculty View Feedback Page
def display_feedback_view():
    # Create a new window for faculty feedback view
    faculty_root = tkinter.Toplevel()
    faculty_root.title("Faculty View Feedback Page")
    faculty_root.geometry("400x400")
    faculty_root.configure(bg="#FAD7A0")
    
    
    # Display title
    title_label = tkinter.Label(faculty_root, text="Faculty View Feedback Page", bg="#FAD7A0", font=("Arial", 15))
    title_label.place(x=80, y=10)

    # Function to exit the faculty window
    def exit_faculty_view():
        faculty_root.destroy()

    # Display student feedback if available
    y1 = 50
    x1 = 20
    
    if student_feedback:
        for i, feedback in enumerate(student_feedback):
            answer_label = tkinter.Label(faculty_root, text=f"Student Answer #{i+1}:", bg="#FAD7A0", font=("Arial", 10, "bold"))
            answer_label.place(x=x1, y=(i+1) * y1)
            answer_txt = tkinter.Label(faculty_root, text=feedback, bg="#FAD7A0", wraplength=350, justify="left")
            answer_txt.place(x=x1, y=(i+1) * y1 + 20)
    else:
        no_feedback_label = tkinter.Label(faculty_root, text="No feedback available.", bg="#FAD7A0")
        no_feedback_label.place(x=120, y=100)
    
    # Exit Button
    exit_btn = tkinter.Button(faculty_root, text="Exit", bg="#F5CBA7", command=exit_faculty_view)
    exit_btn.place(x=160, y=350, width=80)