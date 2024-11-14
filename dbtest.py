import mysql.connector
from pprint import pprint

try:
    connection = mysql.connector.connect(
        host='localhost',
        port=3306,
        user='root',
        password='Nuketown_1980',
        database='facultyfeedbackmanagementsystem'
    )
    cursor = connection.cursor()
    cursor.execute("SHOW TABLES;")
    data = cursor.fetchall()
    pprint(data)
except mysql.connector.Error as err:
    print(f"Error: {err}")
finally:
    if cursor:
        cursor.close()
    if connection:
        connection.close()
