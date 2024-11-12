import mysql.connector
# import mariadb

def GetCursor():
    try:
        return mysql.connector.connect(
            host='localhost',
            port=3306,
            user='root',
            password='Nuketown_1980',
            database='facultyfeedbackmanagementsystem'
        ).cursor()
    except:
        pass
        # print('Maria')
        # return mariadb.connect(
        #     user="root",
        #     password='',
        #     host="localhost",
        #     port=3306,
        #     database="facultyfeedbackmanagementsystem"
        # ).cursor()

def querySQL(query, *args):
    q = query.lower()
    cursor = GetCursor()
    cursor.execute(query, args)
    if " select " in q:
        if " limit 1;" in q:
            return cursor.fetchone()
        else:   
            return cursor.fetchall()
    else:
        cursor.commit()

  
if __name__=="__main__":
    data = Execute("SELECT * FROM feedback WHERE = %s;", "guy@gmail.com")
    print(data)

