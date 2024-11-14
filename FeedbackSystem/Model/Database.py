import mysql.connector
from FeedbackSystem.Model.DatabaseLite import querySQL as querySQLite

def GetCursor():
    return mysql.connector.connect(
        host='feedbacksystem.ch08my6ge6k3.us-east-2.rds.amazonaws.com',
        port=3306,
        user='admin',
        password='Nuketown_1980',
        database='facultyfeedbackmanagementsystem'
    ).cursor()


def querySQL(query, *data):
    try:
        q = query.lower()
        cursor = GetCursor()
        cursor.execute(query, data)
        if " select " in q:
            if " limit 1;" in q:
                return cursor.fetchone()
            else:   
                return cursor.fetchall()
        else:
            cursor.commit()
            return
    # if MySQL is not installed on computer, use SQLite)
    except:
        return querySQLite(query, data)


      

if __name__=="__main__":
    data = querySQL("SELECT * FROM feedback WHERE = %s;", "guy@gmail.com")
    print(data)


