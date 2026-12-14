# Research Registry DBMS

[Jump to Installation and Deployment](#installation-and-deployment)

# Database Design 

The database consists of eight relations designed to comply with Third Normal Form (3NF). The relational schema allows for the storage of researcher, study, and participant data, along with experimental measures and their notes. 

## Relational Schema

![Relational Schema](docs/schema.png)

[View full-resolution PDF](docs/schema.pdf)

## Functional Dependencies

| Relation | Functional Dependency |
| :--- | :--- |
| `RESEARCHER` | Researcher_ID → Name |
| `STUDY` | Study_ID → Title, Start_Date, End_Date, Lead_Researcher_ID, Measurement_Unit | 
| `STUDY_GROUP` | (Study_ID, Group_ID) → Treatment_Type |
| `PARTICIPANT` | Participant_ID → Study_ID, Group_ID, Name |
| `MEASUREMENT` | (Participant_ID, Measurement_Type) → Date, Value |

*Note: RESEARCHER_DEPARTMENT, RESEARCHER_STUDY, and MEASUREMENT_NOTES are omitted because they consist entirely of attributes that form their composite primary keys.*

## Normalization 

Each relation in the Research DBMS contains atomic attribute values, and all non-key attributes are fully dependent on their respective keys without partial or transitive dependencies. Also, every determinant of a nontrivial functional dependency is a superkey of its corresponding relation. 

# Application Functionality 

The additional application script provides an interactive user interface covering three main functions: 

- **Add Pre-study Measurement:** Record a pre-study measurement for a participant while preventing duplicate entries and handling errors.
- **Remove Researcher from Study:** Remove researcher-study associations while enforcing data integrity and logical constraints.
- **Compare Group Results:** Compare participant counts, recorded measurement counts, and mean measurement values across one or more groups within a study.

# Installation and Deployment 

## Software Requirements

- Python 3
- MySQL Server version 8.0.16 or newer
- MySQL Workbench (Recommended)
- Git (optional)

## Step 1: Obtain Source Code

One option for obtaining the code for the DBMS is cloning the git repository using:

```
git clone https://github.com/ellis-jace/Research_Registry_DBMS.git
cd Research_Registry_DBMS
```

Or, by downloading and extracting the repository as a ZIP file. 

## Step 2: Initialize the Database

First, establish a connection to MySQL Server through MySQL Workbench. Then, execute the .sql files in the following order:

1. ResearchDBMS.sql 

2. data.sql (optional)

The first file creates the RESEARCH_DB schema and its corresponding relations. The second file provides synthetic data designed to present the functionality of the DBMS and its application. **These files should only be executed during the initial database setup.** 

## Step 3: Configure the Database Connection

**This step is very important for the DBMS to function without error!**

Open database.py and locate the `connect_db()` function: 


```
# Function to establish database connection 
def connect_db():
    # Return database connection 
    return mysql.connector.connect(
        host="127.0.0.1",
        port=3306,
        user="root",
        database="RESEARCH_DB",
        password = "YOUR_PASSWORD"
    )
```

**Replace** `YOUR_PASSWORD` **with the password associated with your local MySQL account.**

## Step 4: Install Python Dependencies 

Ensure that Python 3 is installed and up to date on your device. Then, navigate to the DBMS folder directory in your device's Terminal and execute the following line: 

```
python3 -m pip install -r requirements.txt
```

*This command installs the dependencies listed in the attached* `requirements.txt` *file.*

## Step 5: Launch the Application 

If dependencies install without error, run the following command:

```
python3 -m streamlit run app.py
```

*This command runs the application python file, and should automatically open an interface in your default web browser.*

**If this command does not automatically open a browser window, navigate to:** http://localhost:8501 

**MySQL Server must remain running while the application is in use!**

# Implementation Assumptions

- Each participant belongs to one treatment group within one study. 
- Group identifiers are unique within a study but do not need to be unique across all studies. 
- Each participant may have only one measurement of each measurement type. 
- Each study utilizes a consistent measurement unit. 
- A study may exist without associated researchers or a lead researcher. 
- Missing measurements are represented by the absence of a corresponding measurement record. 

# Development 

MySQL Server and MySQL Workbench were used to create the SQL Schema structure and synthentic data input. 

Developed by Jace Ellis. Generative AI was used to develop an interactive user interface.