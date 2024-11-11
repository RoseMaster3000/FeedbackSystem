import tkinter
from tkinter import messagebox

# Initial setup
y1 = 50
x1 = 50
x2 = 200
bg_color = "#AED6F1"
button_color = "#D5F5E3"
button_width = 100
root = tkinter.Tk()

root.title("Find Employee")
root.geometry("400x300")
root.configure(bg=bg_color)

# Function to search for an employee
def search_employee():
    first_name = search_first_txt.get()
    last_name = search_last_txt.get()

    if first_name and last_name:
        # Database search logic
        import mysql.connector
        mydb = mysql.connector.connect(
            host='localhost',
            port=3306,
            user='root',
            password='Nuketown_1980',
            database='facultyfeedbackmanagementsystem'
        )
        mycursor = mydb.cursor()

        # Search for the employee based on first and last name
        mycursor.execute(
            "SELECT * FROM registration WHERE Role = 'Faculty' AND FirstName = %s AND LastName = %s;",
            (first_name, last_name)
        )
        result = mycursor.fetchone()

        if result:
            info = list(result)
            info[5] = "--PASSWORD REDACTED--"
            messagebox.showinfo("Search Result", f"Employee Found: {info}")
        else:
            messagebox.showerror("Error", "Employee not found!")
    else:
        messagebox.showerror("Incomplete Fields", "Please enter both first and last names")


def display_employee_find():
    # UI elements for the Find Employee page
    find_title = tkinter.Label(root, text="Find Employee", bg=bg_color, font=("Arial", 15))
    find_title.place(x=120, y=10)

    search_first_label = tkinter.Label(root, text="Enter First Name", bg=bg_color)
    search_first_label.place(x=x1, y=y1)
    search_first_txt = tkinter.Entry(root)
    search_first_txt.place(x=x2, y=y1)

    search_last_label = tkinter.Label(root, text="Enter Last Name", bg=bg_color)
    search_last_label.place(x=x1, y=2*y1)
    search_last_txt = tkinter.Entry(root)
    search_last_txt.place(x=x2, y=2*y1)

    # Search and Employee Details buttons
    search_btn = tkinter.Button(root, text="Search", bg=button_color, command=search_employee)
    search_btn.place(x=x1, y=3*y1, width=button_width)

    # Start the application
    root.mainloop()
