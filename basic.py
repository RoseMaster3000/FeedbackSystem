

# from tkinter import *
# window = Tk()
# window.mainloop()



import mysql.connector

print("Starting connection...")
try:
    db = mysql.connector.connect(host='feedbacksystem.ch08my6ge6k3.us-east-2.rds.amazonaws.com', port=3306, user='admin', password='Nuketown_1980', database='facultyfeedbackmanagementsystem')
    print("Connected to database!")
except mysql.connector.Error as err:
    print("Error connecting to database:", err)


cursor = db.cursor(buffered=True)
db.close()
