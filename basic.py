

# from tkinter import *
# window = Tk()
# window.mainloop()



import mysql.connector

print("Hello")
db = mysql.connector.connect(host='feedbacksystem.ch08my6ge6k3.us-east-2.rds.amazonaws.com', port=3306, user='admin', password='Nuketown_1980', database='facultyfeedbackmanagementsystem')
print("World")

cursor = db.cursor(buffered=True)
db.close()
