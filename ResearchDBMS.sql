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
    Lead_Researcher_ID INT NULL, 
    Measurement_Unit VARCHAR(50) NOT NULL,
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
    Value DECIMAL(15, 4) NOT NULL, 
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
