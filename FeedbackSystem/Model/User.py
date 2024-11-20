from FeedbackSystem.Model.Database import querySQL

class User():
    @classmethod
    def fetchOne(cls, identifier):
        if type(identifier) == str:
            info = querySQL(
                "SELECT * FROM USERS WHERE EmailAddress = %s LIMIT 1;",
                identifier
            )
        elif type(identifier) == int:
            info = querySQL(
                "SELECT * FROM USERS WHERE ID = %s LIMIT 1;",
                identifier
            )
        else:
            raise Exception(f"Can not fetch a user by {kwargs}")

        if info==None:
            return None
        else:
            return cls(info)

    @classmethod
    def fetchAll(cls):
        data = querySQL("SELECT * FROM USERS;")
        return [cls(d) for d in data]

    @classmethod
    def fetchAllStudent(cls):
        data = querySQL("SELECT * FROM USERS WHERE Role='Student';")
        return [cls(d) for d in data]

    @classmethod
    def fetchAllFaculty(cls):
        data = querySQL("SELECT * FROM USERS WHERE Role='Faculty';")
        return [cls(d) for d in data]


    @classmethod
    def create(cls, registrationForm):
        userID = querySQL(
            "INSERT INTO USERS (EmailAddress,FirstName,LastName,PhoneNumber,Password,Role) VALUES (%s, %s, %s, %s, %s, %s)",
            registrationForm["email address"],
            registrationForm["first name"],
            registrationForm["last name"],
            registrationForm["phone number"],
            registrationForm["password"],
            registrationForm["role"]
        )

        print("USER ID:", userID)

        if userID==None:
            return None
        else:
            return User.fetchOne(userID)

    def __repr__(self):
        return f"<User#{self.ID}:[{self.FirstName}_{self.LastName}]>"

    def print(self):
        print(f"{'user id':>15} │ {self.ID}")
        print(f"{'email address':>15} │ {self.EmailAddress}")
        print(f"{'first name':>15} │ {self.FirstName}")
        print(f"{'last name':>15} │ {self.LastName}")
        print(f"{'phone number':>15} │ {self.PhoneNumber}")
        print(f"{'password':>15} │ {self.Password}")
        print(f"{'role':>15} │ {self.Role}")

    def __init__(self, info):
        self.ID = info[0]
        self.EmailAddress = info[1]
        self.FirstName = info[2]
        self.LastName = info[3]
        self.FullName = f"{self.FirstName} {self.LastName}"
        self.PhoneNumber = info[4]
        self.Password = info[5]
        self.Role = info[6]


    def update(self, key, value):
        # update object
        setattr(self, key, value)
        # update SQL
        userID = querySQL(
            f"UPDATE USERS SET {key} = %s WHERE ID = %s",
            value,
            self.ID
        )
