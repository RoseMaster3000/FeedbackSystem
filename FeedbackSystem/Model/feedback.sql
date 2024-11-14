USE FacultyFeedbackManagementSystem;
-- SHOW TABLES;
-- DROP TABLE Feedback;
-- DROP TABLE registration;

CREATE TABLE users (
    ID INT PRIMARY KEY,
    EmailAddress VARCHAR(100) NOT NULL UNIQUE,
    FirstName VARCHAR(50) NOT NULL,
    LastName VARCHAR(50) NOT NULL,
    PhoneNumber VARCHAR(15),
    Password VARCHAR(255) NOT NULL,
    Role VARCHAR(8) NOT NULL
);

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
    FOREIGN KEY (ReviewerID) REFERENCES users(id),
    FOREIGN KEY (RevieweeID) REFERENCES users(id)
);
