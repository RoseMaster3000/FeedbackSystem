CREATE TABLE feedback (
    FeedbackID INT PRIMARY KEY,
    ReviewerID INT,
    RevieweeID INT,
    Clarity TEXT,
    Engagement TEXT,
    Curriculum TEXT,
    Accessiblity TEXT,
    Practicality TEXT,
    Rating INT,
    FOREIGN KEY (ReviewerID) REFERENCES registration(id),
    FOREIGN KEY (RevieweeID) REFERENCES registration(id)
);