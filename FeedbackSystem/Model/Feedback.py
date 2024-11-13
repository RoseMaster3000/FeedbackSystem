from FeedbackSystem.Model.Database import querySQL

class Feedback():
    @classmethod
    def fetchOne(cls, FeedbackID):
        info = querySQL(
            "SELECT * FROM feedback WHERE FeedbackID = %s LIMIT 1;",
            (FeedbackID)
        )
        return cls(info)


    @classmethod
    def fetchMany(cls, RevieweeID):
        infos = querySQL(
            "SELECT * FROM feedback WHERE RevieweeID = %s;",
            (FeedbackID)
        )
        return [cls(i) for i in infos]


    @classmethod
    def fetchAll(cls):
        infos = querySQL("SELECT * FROM feedback;")
        return [cls(i) for i in infos]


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
            ⦁ Clarity: {self.Clarity}
            ⦁ Engagement: {self.Engagement}
            ⦁ Curriculum: {self.Curriculum}
            ⦁ Accessiblity: {self.Accessiblity}
            ⦁ Practicality: {self.Practicality}
            ⦁ Rating: {self.Rating} / 5
        """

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
        self.Rating = info[7]



