import mysql.connector
from FeedbackSystem.Model.DatabaseLite import querySQL as querySQLite

def GetCursor():
    return mysql.connector.connect(
        host='localhost',
        port=3306,
        user='root',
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
    # if MySQL is not installed on computer, use SQLite)
    except:
        return querySQLite(query, data)


      

if __name__=="__main__":
    data = querySQL("SELECT * FROM feedback WHERE = %s;", "guy@gmail.com")
    print(data)


