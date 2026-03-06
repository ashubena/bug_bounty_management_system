CREATE DATABASE IF NOT EXISTS bug_bounty_db;
USE bug_bounty_db;

CREATE TABLE Users (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    email VARCHAR(255) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL,
    role ENUM('Admin', 'Company', 'Hacker') NOT NULL
);

CREATE TABLE Companies (
    company_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    company_name VARCHAR(255) NOT NULL,
    industry VARCHAR(100),
    contact_email VARCHAR(255),
    FOREIGN KEY (user_id) REFERENCES Users(user_id) ON DELETE CASCADE
);

CREATE TABLE Hackers (
    hacker_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    reputation_points INT DEFAULT 0,
    FOREIGN KEY (user_id) REFERENCES Users(user_id) ON DELETE CASCADE
);

CREATE TABLE Programs (
    program_id INT AUTO_INCREMENT PRIMARY KEY,
    company_id INT NOT NULL,
    title VARCHAR(255) NOT NULL,
    description TEXT,
    reward_range VARCHAR(100),
    start_date DATE,
    end_date DATE,
    FOREIGN KEY (company_id) REFERENCES Companies(company_id) ON DELETE CASCADE
);

CREATE TABLE Submissions (
    submission_id INT AUTO_INCREMENT PRIMARY KEY,
    program_id INT NOT NULL,
    hacker_id INT NOT NULL,
    vulnerability_type VARCHAR(100) NOT NULL,
    severity VARCHAR(20) NOT NULL,
    description TEXT,
    submission_date DATE,
    status ENUM('Pending', 'Approved', 'Rejected') DEFAULT 'Pending',
    FOREIGN KEY (program_id) REFERENCES Programs(program_id) ON DELETE CASCADE,
    FOREIGN KEY (hacker_id) REFERENCES Hackers(hacker_id) ON DELETE CASCADE,
    CONSTRAINT chk_severity CHECK (severity IN ('Low', 'Medium', 'High', 'Critical'))
);

CREATE TABLE Rewards (
    reward_id INT AUTO_INCREMENT PRIMARY KEY,
    submission_id INT NOT NULL,
    amount DECIMAL(10, 2) NOT NULL,
    payment_status ENUM('Pending', 'Paid') DEFAULT 'Pending',
    payment_date DATE,
    FOREIGN KEY (submission_id) REFERENCES Submissions(submission_id) ON DELETE CASCADE
);
