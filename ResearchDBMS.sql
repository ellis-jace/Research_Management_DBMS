DROP SCHEMA RESEARCH_DB; 
CREATE SCHEMA RESEARCH_DB; 
USE RESEARCH_DB;

# -- Research Study Database Management System -- 

# Create Relation Tables
CREATE TABLE RESEARCHER(
    Researcher_ID INT PRIMARY KEY, 
    Name VARCHAR(50) NOT NULL
);

CREATE TABLE RESEARCHER_DEPARTMENT(
    Researcher_ID INT NOT NULL, 
    Research_Department VARCHAR(50) NOT NULL,
    PRIMARY KEY (Researcher_ID, Research_Department),
    FOREIGN KEY (Researcher_ID) REFERENCES RESEARCHER(Researcher_ID)
);

CREATE TABLE STUDY(
    Study_ID INT NOT NULL, 
    Title VARCHAR(100) NOT NULL, 
    Start_Date DATE NOT NULL, 
    End_Date DATE NOT NULL, 
    CHECK(End_Date >= Start_Date),
    Lead_Researcher_ID INT NOT NULL, 
    PRIMARY KEY (Study_ID),
    FOREIGN KEY (Lead_Researcher_ID) REFERENCES RESEARCHER(Researcher_ID)
);

CREATE TABLE RESEARCHER_STUDY(
    Researcher_ID INT NOT NULL, 
    Study_ID INT NOT NULL, 
    FOREIGN KEY (Researcher_ID) REFERENCES RESEARCHER(Researcher_ID), 
    FOREIGN KEY (Study_ID) REFERENCES STUDY(Study_ID), 
    PRIMARY KEY (Researcher_ID, Study_ID)
);  

CREATE TABLE STUDY_GROUP(
    Study_ID INT NOT NULL, 
    Group_ID INT NOT NULL, 
    Treatment_Type VARCHAR(50) NOT NULL, 
    FOREIGN KEY (Study_ID) REFERENCES STUDY(Study_ID), 
    PRIMARY KEY (Study_ID, Group_ID)
);

CREATE TABLE PARTICIPANT(
    Participant_ID INT NOT NULL, 
    Study_ID INT NOT NULL, 
    Group_ID INT NOT NULL, 
    Name VARCHAR(50) NOT NULL, 
    FOREIGN KEY (Study_ID, Group_ID) 
        REFERENCES STUDY_GROUP(Study_ID, Group_ID), 
    PRIMARY KEY (Participant_ID)
);  

CREATE TABLE MEASUREMENT(
    Participant_ID INT NOT NULL, 
    Measurement_Type VARCHAR(50) NOT NULL, 
    Date DATE NOT NULL, 
    Value VARCHAR(20) NOT NULL, 
    Measurement_Unit VARCHAR(50) NOT NULL,
    FOREIGN KEY (Participant_ID) REFERENCES PARTICIPANT(Participant_ID), 
    PRIMARY KEY (Participant_ID, Measurement_Type)
);

CREATE TABLE MEASUREMENT_NOTES(
    Participant_ID INT NOT NULL, 
    Measurement_Type VARCHAR(50) NOT NULL, 
    Note VARCHAR(100) NOT NULL, 
    FOREIGN KEY (Participant_ID, Measurement_Type) 
        REFERENCES MEASUREMENT(Participant_ID, Measurement_Type), 
    PRIMARY KEY (Participant_ID, Measurement_Type, Note)
);

# Populate Tables with Tuples
INSERT INTO RESEARCHER
    VALUES
    (1, "Chris Arthur"), 
    (2, "Ruth Buchanan"), 
    (3, "Ben Henry"),
    (4, "Matthew Harrison"),
    (5, "John Holden"),
    (6, "Sarah Nguyen"),
    (7, "James Hahn"),
    (8, "Fred Donaldson"),
    (9, "Mallory Alexander"),
    (10, "Emma Jones");

INSERT INTO RESEARCHER_DEPARTMENT
    VALUES
    (1, "Biostatistics"),
    (2, "Biostatistics"), 
    (3, "Software Engineering"),
    (4, "Software Engineering"), 
    (5, "Software Engineering"),
    (6, "Cybersecurity"), 
    (7, "Cybersecurity"), 
    (8, "Archaeology"),
    (9, "Archaeology"),
    (10, "Archaeology");

INSERT INTO STUDY
    VALUES
    (1, "The Effects of Sleep Duration on Cardiovascular Health in Young Adults", '2025-05-10', '2026-11-10', 1),
    (2, "The Impact of Code Review Practices on Software Detect Rates", '2026-01-20', '2027-04-20', 3),
    (3, "The Effectiveness of Multi-Factor Authentication in Preventing Unauthorized Access", '2026-04-01', '2027-04-01', 6),
    (4, "Environmental Effects on Artifact Preservation", '2024-06-15', '2027-06-15');

INSERT INTO RESEARCHER_STUDY
    VALUES
    (1, 1), 
    (2, 1), 
    (3, 2), 
    (4, 2), 
    (5, 2), 
    (6, 3), 
    (7, 3), 
    (8, 4), 
    (9, 4), 
    (10, 4); 

INSERT INTO STUDY_GROUP 
    VALUES
    (1, 1, "8 hours of sleep"), 
    (1, 2, "6 hours of sleep"), 
    (1, 3, "9 hours of sleep"),

    (2, 1, "No formal code review"), 
    (2, 2, "Peer code review"),
    (2, 3, "Automated code review"),

    (3, 1, "Password-only Authentication"),
    (3, 2, "SMS Authentication"),
    (3, 3, "App-Based Authentication"),

    (4, 1, "Ambient environment humidity"),
    (4, 2, "High humidity"),
    (4, 3, "Low humidity");

INSERT INTO PARTICIPANT
    VALUES
    (1, 1, 1, "Jordan Walker"), 
    (2, 1, 1, "Jim Edmonds"),
    (3, 1, 2, "David Eckstein"),
    (4, 1, 2, "Steve Carlton"),
    (5, 1, 3, "Roger Connor"), 
    (6, 1, 3, "Walter Alston"),

    (7, 2, 1, "Ethan Brooks"), 
    (8, 2, 1, "Sarah Mitchell"),
    (9, 2, 2, "Daniel Reed"), 
    (10, 2, 2, "Olivia Hayes"),
    (11, 2, 3, "James Carter"), 
    (12, 2, 3, "Emily Parker"),

    (13, 3, 1, "User_001"),
    (14, 3, 1, "User_002"),
    (15, 3, 2, "User_003"),
    (16, 3, 2, "User_004"),
    (17, 3, 3, "User_005"),
    (18, 3, 3, "User_006"),

    (19, 4, 1, "Ceramic Vessel A"),
    (20, 4, 1, "Clay Tablet A"), 
    (21, 4, 1, "Bronze Pendant A"),
    (22, 4, 2, "Ceramic Vessel B"),
    (23, 4, 2, "Clay Tablet B"),
    (24, 4, 2, "Bronze Pendant B"),
    (25, 4, 3, "Ceramic Vessel C"),
    (26, 4, 3, "Clay Tablet C"),
    (27, 4, 3, "Bronze Pendant C");

INSERT INTO MEASUREMENTS
    VALUES
    (1, "Week 1", '2025-5-17', 72, "BPM"),
    (1, "Week 4", '2025-6-7', 70, "BPM"),
    (2, "Week 1", '2025-5-17', 68, "BPM"),
    (2, "Week 4", '2025-6-7', 69, "BPM"),
    (3, "Week 1", '2025-5-17', 74, "BPM"),
    (3, "Week 4", '2025-6-7', 81, "BPM"),
    (4, "Week 1", '2025-5-17', 71, "BPM"),
    (4, "Week 4", '2025-6-7', 77, "BPM"),
    (5, "Week 1", '2025-5-17', 73, "BPM"),
    (5, "Week 4", '2025-6-7', 67, "BPM"),
    (6, "Week 1", '2025-5-17', 70, "BPM"),
    (6, "Week 4", '2025-6-7', 66, "BPM"),

    (7, "Sprint 1", '2026-4-20', 12, "Defects/1,000 Lines"),
    (7, "Sprint 2", '2026-6-20', 14, "Defects/1,000 Lines"),
    (8, "Sprint 1", '2026-4-20', 10, "Defects/1,000 Lines"),
    (8, "Sprint 2", '2026-6-20', 11, "Defects/1,000 Lines"),
    (9, "Sprint 1", '2026-4-20', 8,  "Defects/1,000 Lines"),
    (9, "Sprint 2", '2026-6-20', 6, "Defects/1,000 Lines"),
    (10, "Sprint 1", '2026-4-20', 7, "Defects/1,000 Lines"),
    (10, "Sprint 2", '2026-6-20', 4, "Defects/1,000 Lines"),
    (11, "Sprint 1", '2026-4-20', 6, "Defects/1,000 Lines"),
    (11, "Sprint 2", '2026-6-20', 3, "Defects/1,000 Lines"),
    (12, "Sprint 1", '2026-4-20', 8, "Defects/1,000 Lines"),
    (12, "Sprint 2", '2026-6-20', 5, "Defects/1,000 Lines"), 

    