-- USE FacultyFeedbackManagementSystem;
-- SHOW TABLES;
-- DROP TABLE Feedback;
-- DROP TABLE registration;

CREATE TABLE USERS (
    ID INT PRIMARY KEY NOT NULL AUTO_INCREMENT,
    EmailAddress VARCHAR(100) NOT NULL UNIQUE,
    FirstName VARCHAR(50) NOT NULL,
    LastName VARCHAR(50) NOT NULL,
    PhoneNumber VARCHAR(15),
    Password VARCHAR(255) NOT NULL,
    Role VARCHAR(8) NOT NULL
);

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
    FOREIGN KEY (ReviewerID) REFERENCES users(ID),
    FOREIGN KEY (RevieweeID) REFERENCES users(ID)
);
