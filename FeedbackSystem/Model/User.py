from FeedbackSystem.Model.Database import querySQL

class User():
    @classmethod
    def fetchOne(cls, email):
        info = querySQL(
            "SELECT * FROM users WHERE EmailAddress = %s LIMIT 1;",
            email
        )
        if info==None:
            return None
        else:
            return cls(info)

    @classmethod
    def fetchAll(cls):
        infos = querySQL("SELECT * FROM users;")
        return [cls(i) for i in infos]

    @classmethod
    def create(cls, registrationForm):
        querySQL(
            "INSERT INTO users VALUES (%s, %s, %s, %s, %s, %s, %s)",
            registrationForm["employee id"],
            registrationForm["first name"],
            registrationForm["last name"],
            registrationForm["email address"],
            registrationForm["phone number"],
            registrationForm["password"],
            registrationForm["role"]
        )
        return User.fetchOne(registrationForm["email address"])

    def __repr__(self):
        return f"<User:[{self.email}]>"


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
