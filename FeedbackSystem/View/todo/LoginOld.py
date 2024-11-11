
# PART 2+3: ( Student Login / Faculty Login )
import tkinter
import mysql.connector

from FeedbackSystem import root, clear
from FeedbackSystem.Registration import display_registration
from FeedbackSystem.ResetPassword import display_reset_password


# Variables


# Login Button Action
def click_login():
    email = email_txt.get()
    password = password_txt.get()
    
    # SUCESSFUL LOGIN
    if email=="admin":
        role = "Student"
        tkinter.messagebox.showinfo("Login", f"{role} Login Successful")
        root.destroy()
        if role=="Student":
            from Feedback_Give import USER
            USER = email
            import Feedback_Give
        else:
            import Feedback_View


    # [GATE 1] Login attempt with blank fileds
    if not (id and password):
        tkinter.messagebox.showerror("Incomplete Fields", "Please enter ID and password.")
        return

    # Query database / fetch user info
    mydb = mysql.connector.connect(
        host='localhost', port=3306,
        user='root', password='Nuketown_1980',
        database='facultyfeedbackmanagementsystem'
    )
    mycursor = mydb.cursor()
    mycursor.execute(
        "SELECT Password, Role FROM registration WHERE email = %s",
        (email)
    )
    mycursor.execute(command)
    info = mycursor.fetchall()



    # [GATE 2] User ID was not found in database
    if not info:
        tkinter.messagebox.showerror(
            "Invalid User", "User with that emial does not exist.")
        return

    # [GATE 3] Password is wrong
    pwd = info[0][0]
    if pwd != password:
        tkinter.messagebox.showerror("Incorrect Password", "Retry password!!")
        return
    
    # SUCESSFUL LOGIN
    role = info[0][1]
    tkinter.messagebox.showinfo("Login", f"{role} Login Successful")
    root.destroy()
    if role=="Student":
        from Feedback_Give import USER
        USER = email
        import Feedback_Give
    else:
        import Feedback_View


# Screen Display
def display_login():
    clear()

    # Labels and inputs for login (Faculty / Students)
    title = tkinter.Label(root, text="Login",
                          bg=bg_color, font=("Georgia", 15))
    title.place(x=x2, y=10)

    email_label = tkinter.Label(root, text="Email", bg=bg_color)
    email_label.place(x=x1, y=y1)

    email_txt = tkinter.Entry(root)
    email_txt.place(x=x2, y=y1)

    password_label = tkinter.Label(root, text="Password", bg=bg_color)
    password_label.place(x=x1, y=2 * y1)

    password_txt = tkinter.Entry(root, show="*")
    password_txt.place(x=x2, y=2 * y1)

    # Buttons
    login_btn = tkinter.Button(
        root, text="Login", bg=button_color, command=click_login)
    login_btn.place(x=x1, y=3 * y1, width=button_width)

    cancel_btn = tkinter.Button(
        root, text="Exit", bg=button_color, command=root.destroy)
    cancel_btn.place(x=x2, y=3 * y1, width=button_width)

    forgot_btn = tkinter.Button(
        root, text="Reset Password", bg=button_color, command=display_reset_password)
    forgot_btn.place(x=x1, y=4 * y1, width=button_width)

    register_btn = tkinter.Button(
        root, text="Register", bg=button_color, command=display_registration)
    register_btn.place(x=x2, y=4 * y1, width=button_width)

    # Start main loop
    root.mainloop()
