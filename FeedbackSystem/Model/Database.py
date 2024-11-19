import mysql.connector


def querySQL(query, *data):
    q = query.lower()
    try:
        # Connect to DB
        db = mysql.connector.connect(
            host='feedbacksystem.ch08my6ge6k3.us-east-2.rds.amazonaws.com',
            port=3306,
            user='admin',
            password='Nuketown_1980',
            database='facultyfeedbackmanagementsystem'
        )
        cursor = db.cursor(buffered=True)

        # Run Command
        result = True
        cursor.execute(query, data)
        if "show tables" in q:
            result = cursor.fetchall()
        elif "select " in q:
            if " limit 1;" in q:
                result = cursor.fetchone()
            else:   
                result = cursor.fetchall()
        else: # insert, update, drop
            db.commit()
            result = cursor.lastrowid

        
        # Return result
        db.close()
        return result

    # Database failed at some point
    except Exception as e:
        print("[[[ Database Error ]]]")
        print(query)
        print(e)
        return None


def createTables():
    querySQL("""
        CREATE TABLE USERS (
            ID INT PRIMARY KEY NOT NULL AUTO_INCREMENT,
            EmailAddress VARCHAR(100) NOT NULL UNIQUE,
            FirstName VARCHAR(50) NOT NULL,
            LastName VARCHAR(50) NOT NULL,
            PhoneNumber VARCHAR(15),
            Password VARCHAR(255) NOT NULL,
            Role VARCHAR(8) NOT NULL
        );
    """)
    querySQL("""
        CREATE TABLE FEEDBACK (
            ID INT PRIMARY KEY NOT NULL AUTO_INCREMENT,
            ReviewerID INT,
            RevieweeID INT,
            Clarity TEXT,
            Engagement TEXT,
            Curriculum TEXT,
            Accessiblity TEXT,
            Practicality TEXT,
            Rating INT,
            FOREIGN KEY (ReviewerID) REFERENCES USERS(ID),
            FOREIGN KEY (RevieweeID) REFERENCES USERS(ID)
        );
    """)


def nukeTables():
    print("DESTROYING ALL TABLES!")
    tables = listTables()
    for t in tables:
        querySQL(f"DROP TABLE {t}")


def listTables():
    return [t[0] for t in querySQL("SHOW TABLES;")]


