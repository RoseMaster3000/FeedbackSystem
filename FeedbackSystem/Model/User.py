from FeedbackSystem.Model.Database import querySQL

class User():
    @classmethod
    def fetch(cls, email):
        # Query database / fetch user info
        cursor = GetCursor()
        mycursor.execute(
            "SELECT * FROM users WHERE email = %s",
            (email)
        )
        info = mycursor.fetchone()
        return cls(info)


    def __init__(self, info):
        self.id = info[0]

        self.emailaddress = info[1]
        self.email_address = info[1]
        self.email = info[1]

        self.firstname = info[2]
        self.first_name = info[2]
        self.first = info[2]

        self.last = info[3]
        self.lastname = info[3]
        self.last_name = info[3]

        self.phone = info[4]
        self.phonenumber = info[4]
        self.phone_number = info[4]

        self.password = info[5]
        self.role = info[6]


    def update(self, key, value):
        # setattr(self, key, value)
        pass        
