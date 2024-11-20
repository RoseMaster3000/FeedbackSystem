from FeedbackSystem.Model.Database import querySQL
from FeedbackSystem.Model.User import User

class Feedback():
    @classmethod
    def fetchOne(cls, FeedbackID:int):
        info = querySQL(
            "SELECT * FROM FEEDBACK WHERE FeedbackID = %s LIMIT 1;",
            (FeedbackID)
        )
        return cls(info)

    # get all feedback for a specific Faculty User ID
    @classmethod
    def fetchMany(cls, RevieweeID):
        infos = querySQL(
            "SELECT * FROM FEEDBACK WHERE RevieweeID = %s;",
            (RevieweeID)
        )
        return [cls(i) for i in infos]


    @classmethod
    def fetchAll(cls):
        infos = querySQL("SELECT * FROM FEEDBACK;")
        return [cls(i) for i in infos]

    @classmethod
    def create(cls, feedbackForm):
        feedbackID = querySQL(
            "INSERT INTO FEEDBACK (ReviewerID,RevieweeID,Clarity,Engagement,Curriculum,Accessiblity,Practicality,Rating) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)",
            feedbackForm["ReviewerID"],
            feedbackForm["RevieweeID"],
            feedbackForm["Clarity"],
            feedbackForm["Engagement"],
            feedbackForm["Curriculum"],
            feedbackForm["Accessiblity"],
            feedbackForm["Practicality"],
            feedbackForm["Rating"]
        )
        if feedbackID==None: return None
        else: return User.fetchOne(feedbackID)


    def __dict__(self):
        return {
            "Clarity": self.Clarity,
            "Engagement": self.Engagement,
            "Curriculum": self.Curriculum,
            "Accessiblity": self.Accessiblity,
            "Practicality": self.Practicality,
            "Rating": self.Rating
        }

    def __str__(self):
        return f"""
(by user#{self.Reviewer.ID}, {self.Reviewer.FullName})
⦁ Clarity: {self.Clarity}
⦁ Engagement: {self.Engagement}
⦁ Curriculum: {self.Curriculum}
⦁ Accessiblity: {self.Accessiblity}
⦁ Practicality: {self.Practicality}
⦁ Rating: {self.Rating} / 5
        """

    def print(self):
        print(str(self))

    def __init__(self, info):
        self.FeedbackID = info[0]

        self.ReviewerID = info[1]
        self.Reviewer = User.fetchOne(self.ReviewerID)
        
        self.RevieweeID = info[2]
        self.Reviewee = User.fetchOne(self.RevieweeID)

        self.Clarity = info[3]
        self.Engagement = info[4]
        self.Curriculum = info[5]
        self.Accessiblity = info[6]
        self.Practicality = info[7]
        self.Rating = info[8]



