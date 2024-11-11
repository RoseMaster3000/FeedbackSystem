import tkinter
import mysql.connector
from tkinter import messagebox
USER = ""

# Initial setup
y1 = 50
x1 = 50
x2 = 200
bg_color = "#AED6F1"
button_color = "#D5F5E3"
button_width = 150
root = tkinter.Tk()

root.title("Employee Details")
root.geometry("400x400")
root.configure(bg=bg_color)

# Function to search for an employee and list basic information
def search_employee():
    employee_id = employee_id_txt.get()

    if employee_id:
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

        # Search for the employee by ID
        mycursor.execute("SELECT * FROM employee_details WHERE Employee_ID = %s", (employee_id,))
        result = mycursor.fetchone()

        if result:
            # Display basic info and role
            basic_info_message = f"ID: {result[0]}\nFirst Name: {result[1]}\nLast Name: {result[2]}\nEmail: {result[3]}"
            company_role_message = f"Role: {result[5]}"  # Assuming column 5 is the role
            basic_info_label.config(text=basic_info_message)
            role_label.config(text=company_role_message)
        else:
            messagebox.showerror("Error", "Employee not found!")
    else:
        messagebox.showerror("Incomplete Fields", "Please enter an Employee ID")

# UI elements for the Employee Details page
title_label = tkinter.Label(root, text="Employee Details", bg=bg_color, font=("Arial", 15))
title_label.place(x=120, y=10)

employee_id_label = tkinter.Label(root, text="Enter Employee ID", bg=bg_color)
employee_id_label.place(x=x1, y=y1)
employee_id_txt = tkinter.Entry(root)
employee_id_txt.place(x=x2, y=y1)

# Labels to display employee information
basic_info_label = tkinter.Label(root, text="Basic Information:", bg=bg_color, font=("Arial", 12), anchor="w", justify="left")
basic_info_label.place(x=x1, y=2*y1, width=300)

role_label = tkinter.Label(root, text="Company Role:", bg=bg_color, font=("Arial", 12), anchor="w", justify="left")
role_label.place(x=x1, y=4*y1, width=300)

# Search button
search_btn = tkinter.Button(root, text="Search for Employee", bg=button_color, command=search_employee)
search_btn.place(x=120, y=6*y1, width=button_width)

# Start the application
root.mainloop()
