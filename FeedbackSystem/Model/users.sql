USE FacultyFeedbackManagementSystem;

CREATE TABLE users (
    ID INT PRIMARY KEY,
    EmailAddress VARCHAR(100) NOT NULL UNIQUE,
    FirstName VARCHAR(50) NOT NULL,
    LastName VARCHAR(50) NOT NULL,
    PhoneNumber VARCHAR(15),
    Password VARCHAR(255) NOT NULL,
    Role ENUM('Student', 'Faculty') NOT NULL
);

show tables;

--------------------------

