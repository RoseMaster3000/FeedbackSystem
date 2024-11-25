from FeedbackSystem.Model.User import User
from FeedbackSystem.Model.Feedback import Feedback
from FeedbackSystem.Model.Database import querySQL, listTables, createTables, nukeTables

# ------ DESTROY TABLES
# nukeTables()

# ------ GET CURRENT TABLES
tables = listTables()
print("CURRENT TABLES:", tables)

# ------ INITIAL CREATE TABLE
if tables == []:
    print("No tables found...intitializing tables...")
    createTables()
    tables = listTables()
    print("CURRENT TABLES:", tables)

# ------ INSERT USER
# form = {
#     "first name": "John",
#     "last name": "Smith",
#     "email address": "john@mail.com",
#     "phone number": "111-222-3344",
#     "password": "password",
#     "role": "Student",
# }
# newUser = User.create(form)
# newUser.print()


# ------ SELECT ALL USERS
everyone = User.fetchAll()
for e in everyone:
    e.print()
    print()


# feeds = Feedback.fetchAll()
# for f in feeds:
    # f.print()
    # print()




# ------ SELECT by EMAIL
# john = User.fetchOne("john@mail.com")
# if john==None:
#     print("John does not exist")
# else:
#     john.print()


# ------ SELECT by ID
# one = User.fetchOne(1)
# if one==None:
#     print("User #1 does not exist")
# else:
#     one.print()



# ------ UPDATE a USER
# one = User.fetchOne(1)
# print("before:", one.EmailAddress)
# one.update("EmailAddress", "john@mail.com")
# print("after:", one.EmailAddress)
# again = User.fetchOne(1)
# print("sql:", again.EmailAddress)


