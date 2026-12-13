USE RESEARCH_DB; 
# -- Research Study Database Management System -- 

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
    (1, "The Effects of Sleep Duration on Cardiovascular Health in Young Adults", '2025-05-10', '2026-11-10', 1, "BPM"),
    (2, "The Impact of Code Review Practices on Software Detect Rates", '2026-01-20', '2027-04-20', 3, "Defects/1,000 Lines"),
    (3, "The Effectiveness of Multi-Factor Authentication in Preventing Unauthorized Access", '2026-04-01', '2027-04-01', 6, "Successful unauthorized logins/100 attempts"),
    (4, "Environmental Effects on Artifact Preservation", '2024-06-15', '2027-06-15', 8, "Cumulative % of original mass lost");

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

INSERT INTO MEASUREMENT
    VALUES
    (1, "Week 1", '2025-5-17', 72),
    (1, "Week 4", '2025-6-7', 70),
    (2, "Week 1", '2025-5-17', 68),
    (2, "Week 4", '2025-6-7', 69),
    (3, "Week 1", '2025-5-17', 74),
    (3, "Week 4", '2025-6-7', 81),
    (4, "Week 1", '2025-5-17', 71),
    (4, "Week 4", '2025-6-7', 77),
    (5, "Week 1", '2025-5-17', 73),
    (5, "Week 4", '2025-6-7', 67),
    (6, "Week 1", '2025-5-17', 70),
    (6, "Week 4", '2025-6-7', 66),

    (7, "Sprint 1", '2026-4-20', 12),
    (7, "Sprint 2", '2026-6-20', 14),
    (8, "Sprint 1", '2026-4-20', 10),
    (8, "Sprint 2", '2026-6-20', 11),
    (9, "Sprint 1", '2026-4-20', 8),
    (9, "Sprint 2", '2026-6-20', 6),
    (10, "Sprint 1", '2026-4-20', 7),
    (10, "Sprint 2", '2026-6-20', 4),
    (11, "Sprint 1", '2026-4-20', 6),
    (11, "Sprint 2", '2026-6-20', 3),
    (12, "Sprint 1", '2026-4-20', 8),
    (12, "Sprint 2", '2026-6-20', 5), 

    (13, "Trial 1", '2026-07-01', 23),
    (13, "Trial 2", '2026-10-01', 18), 
    (14, "Trial 1", '2026-07-01', 19), 
    (14, "Trial 2", '2026-10-01', 24), 
    (15, "Trial 1", '2026-07-01', 5), 
    (15, "Trial 2", '2026-10-01', 9),
    (16, "Trial 1", '2026-07-01', 4), 
    (16, "Trial 2", '2026-10-01', 3), 
    (17, "Trial 1", '2026-07-01', 1), 
    (17, "Trial 2", '2026-10-01', 0), 
    (18, "Trial 1", '2026-07-01', 0), 
    (18, "Trial 2", '2026-10-01', 2), 

    (19, "Week 2", '2025-07-14', 0.12),
    (19, "Week 4", '2025-07-28', 0.23), 
    (20, "Week 2", '2025-07-14', 0.08),
    (20, "Week 4", '2025-07-28', 0.19), 
    (21, "Week 2", '2025-07-14', 0.76),
    (21, "Week 4", '2025-07-28', 0.87), 
    (22, "Week 2", '2025-07-14', 1.24),
    (22, "Week 4", '2025-07-28', 2.87), 
    (23, "Week 2", '2025-07-14', 0.98),
    (23, "Week 4", '2025-07-28', 2.25), 
    (24, "Week 2", '2025-07-14', 1.12),
    (24, "Week 4", '2025-07-28', 2.23), 
    (25, "Week 2", '2025-07-14', 0.03),
    (25, "Week 4", '2025-07-28', 0.07), 
    (26, "Week 2", '2025-07-14', 0.12),
    (26, "Week 4", '2025-07-28', 0.15), 
    (27, "Week 2", '2025-07-14', 0.09),
    (27, "Week 4", '2025-07-28', 0.12);

INSERT INTO MEASUREMENT_NOTES
    VALUES
    (2, "Week 1", "BPM estimated due to technology failure."),
    (18, "Trial 2", "Increase of two (Trial 1 = 0)."),
    (22, "Week 4", "Error = +- 0.08");
