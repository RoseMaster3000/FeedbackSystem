import mysql.connector
from FeedbackSystem.Model.DatabaseLite import querySQL as querySQLite


cursor = mysql.connector.connect(
    host='localhost',
    port=3306,
    user='root',
    password='Nuketown_1980',
    database='facultyfeedbackmanagementsystem'
).cursor()

query = """
    SHOW TABLES;
"""

cursor.execute(query, data)
print(cursor.fetchall())