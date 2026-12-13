# -- Research DBMS --
# Database Connection and Function Definitions

# Import sql connector 
import mysql.connector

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

# Function to add pre-study measurement
def Add_Prestudy_Measurement(Participant_ID, Date, Value):

    # Connect to database and create cursor 
    cnx = connect_db()
    cursor = cnx.cursor(dictionary = True)

    # Use try/catch block for validation and error handling
    try: 
        # Search 'PARTICIPANT' using Participant ID 
        cursor.execute("""
            SELECT * FROM PARTICIPANT
            WHERE Participant_ID = %s;
        """, (Participant_ID,))
        result = cursor.fetchone()

        # If participant is not found, throw error with message 
        if result is None:
            raise ValueError("Participant not found.")

        # Search 'MEASUREMENT' to ensure that a pre-study measure does not already exist for this participant
        cursor.execute("""
            SELECT * FROM MEASUREMENT
            WHERE Participant_ID = %s
            AND LOWER(REPLACE(REPLACE(Measurement_Type, '-', ''), ' ', '')) = 'prestudy';
        """, (Participant_ID,))
        result = cursor.fetchone()

        # If any record exists for 'pre-study', throw an error with corresponding message
        if result is not None: 
            resultValue = result['Value']
            raise ValueError(f"Pre-study measurement already exists for participant with ID {Participant_ID}. (Value: {resultValue})")

        # If no errors have been thrown yet, add record to 'MEASUREMENT' as 'Pre-study' measurement type
        cursor.execute("""
        INSERT INTO MEASUREMENT VALUES (%s, "Pre-study", %s, %s)
        """, (Participant_ID, Date, Value))

        # Commit changes
        cnx.commit()

        # Print success message
        return f"Pre-study measurement for Participant {Participant_ID} successfully recorded."

    # Use 'finally' to close cursor and database connection 
    finally:
        cursor.close()
        cnx.close()

# Function to remove researcher from study 
def Remove_Researcher_From_Study(Researcher_ID, Study_ID): 

    # Establish database connection and cursor 
    cnx = connect_db()
    cursor = cnx.cursor(dictionary = True)

    # Use try/catch block for validation and error handling
    try: 

        # Validate that the selected researcher exists 
        cursor.execute("""
            SELECT * FROM RESEARCHER
            WHERE Researcher_ID = %s
        """, (Researcher_ID,))
        result = cursor.fetchone()

        # If result is empty, throw error with corresponding message
        if result is None: 
            raise ValueError(f"Researcher ID {Researcher_ID} not found.")

        # Validate that selected study exists
        cursor.execute("""
            SELECT * FROM STUDY
            WHERE Study_ID = %s
        """, (Study_ID,))
        result = cursor.fetchone()

        # If result is empty, throw error with corresponding message
        if result is None: 
            raise ValueError(f"Study ID {Study_ID} not found.")

        # Query RESEARCHER_STUDY to validate that selected researcher is associated with selected study
        cursor.execute("""
            SELECT * FROM RESEARCHER_STUDY
            WHERE Researcher_ID = %s AND Study_ID = %s
        """, (Researcher_ID, Study_ID))
        result = cursor.fetchone()

        # If result is empty, throw error with corresponding message
        if result is None: 
            raise ValueError(f"Researcher {Researcher_ID} not currently associated with Study {Study_ID}.")

        # Vaidate that selected researcher is not lead researcher for selected study 
        # Fetch Lead_Researcher_ID from selected study
        cursor.execute("""
            SELECT Lead_Researcher_ID FROM STUDY 
            WHERE Study_ID = %s
        """, (Study_ID,))
        leadResearcher = cursor.fetchone()['Lead_Researcher_ID']

        # Fetch count of researchers associated with the study
        cursor.execute("""
            SELECT COUNT(*) AS Researcher_Count
            FROM RESEARCHER_STUDY
            WHERE Study_ID = %s;
        """, (Study_ID,))
        researcherCount = cursor.fetchone()['Researcher_Count']

        # If lead researcher ID is equal to selected researcher ID and there are
        # more than one researcher associated with the study, raise an error
        if leadResearcher == Researcher_ID and researcherCount > 1:
            raise ValueError(f"Cannot remove lead researcher from study unless all other researchers are removed first.")

        # If all checks pass, remove researcher-study association from RESEARCHER_STUDY and commit
        cursor.execute("""
            DELETE FROM RESEARCHER_STUDY
            WHERE Researcher_ID = %s AND Study_ID = %s;
        """, (Researcher_ID, Study_ID))

        # Remove lead researcher designation if they are the last researcher
        if leadResearcher == Researcher_ID and researcherCount == 1:
            cursor.execute("""
                UPDATE STUDY
                SET Lead_Researcher_ID = NULL
                WHERE Study_ID = %s;
            """, (Study_ID,))
        cnx.commit()

        # Return success message
        return f"Researcher {Researcher_ID} removed from Study {Study_ID}."

    # Use finally to close cursor and database connection
    finally: 
        cursor.close()
        cnx.close()

# Function to compare results from groups within the same study 
def Compare_Group_Results(Study_ID, Group_IDs, Measurement_Type):

    # Validate that Group_IDs list is not empty and does not contain duplicates
    if len(Group_IDs) == 0:
        raise ValueError("At least one group must be specified.")

    if len(Group_IDs) != len(set(Group_IDs)):
        raise ValueError("Duplicate groups cannot be specified.")

    # Establish database connection and cursor 
    cnx = connect_db()
    cursor = cnx.cursor(dictionary = True)

    # Define empty results list
    results = []

    # Use try/catch block for error handling
    try:

        # Validate that the selected Study exists 
        cursor.execute("""
            SELECT * FROM STUDY
            WHERE Study_ID = %s
        """, (Study_ID,))
        result = cursor.fetchone()

        # If result is empty, throw error with corresponding message
        if result is None: 
            raise ValueError(f"Study ID {Study_ID} not found.")
        Measurement_Unit = result['Measurement_Unit']

        # Iterate through Group IDs
        for Group_ID in Group_IDs:

            # Validate that all groups are associated with the selected study 
            cursor.execute("""
                SELECT * FROM STUDY_GROUP
                WHERE Study_ID = %s AND Group_ID = %s;
            """, (Study_ID, Group_ID))
            group = cursor.fetchone()

            # If the length of both groups is zero, raise error with message
            if group is None:
                raise ValueError(f"Group {Group_ID} not associated with Study {Study_ID}.")
        
            # Retrieve group statistics
            cursor.execute("""
                SELECT
                    COUNT(DISTINCT P.Participant_ID) AS Participant_Count,
                    COUNT(M.Value) AS Measurement_Count,
                    AVG(M.Value) AS Mean_Value
                FROM PARTICIPANT AS P
                LEFT JOIN MEASUREMENT AS M
                    ON P.Participant_ID = M.Participant_ID
                    AND Measurement_Type = %s
                WHERE Study_ID = %s AND P.Group_ID = %s;
            """, (Measurement_Type, Study_ID, Group_ID))
            result = cursor.fetchone()

            # Add group results to result list 
            result['Group_ID'] = Group_ID
            result['Treatment_Type'] = group['Treatment_Type']
            result['Measurement_Type'] = Measurement_Type
            result['Unit'] = Measurement_Unit
            results.append(result)

        # Return results list
        return results

    # Use finally block to close cursor and database connection
    finally: 
        cursor.close()
        cnx.close()