import mysql.connector

connection = mysql.connector.connect(
    host='feedbacksystem.ch08my6ge6k3.us-east-2.rds.amazonaws.com',
    port=3306,
    user='admin',
    password='Nuketown_1980',
    database='facultyfeedbackmanagementsystem'
)
cursor = connection.cursor()
cursor.execute("SHOW TABLES;")
data = cursor.fetchall()
print("Tables:", data)


# cursor.execute("CREATE DATABASE facultyfeedbackmanagementsystem")
# cursor.commit()

