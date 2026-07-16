"""
Sample dataset for the College Course Scheduling System.
Represents a realistic B.Tech CSE Semester IV setup.
Replace / extend this with real institutional data as needed.
"""

from models import Faculty, Classroom, Course

FACULTY = [
    Faculty("F1", "Dr. J. Basak", "CSE"),
    Faculty("F2", "Dr. A. Sen", "CSE"),
    Faculty("F3", "Prof. R. Dutta", "CSE"),
    Faculty("F4", "Dr. S. Roy", "CSE"),
    Faculty("F5", "Prof. M. Ghosh", "IT"),
    Faculty("F6", "Dr. P. Sarkar", "Maths"),
]

CLASSROOMS = [
    Classroom("R101", capacity=70, room_type="Lecture"),
    Classroom("R102", capacity=70, room_type="Lecture"),
    Classroom("LabA", capacity=35, room_type="Lab"),
    Classroom("LabB", capacity=35, room_type="Lab"),
]

# Two student groups/sections, each with their own subject basket.
COURSES = [
    # CSE-4A
    Course("C1", "DAA Theory",        "F1", "CSE-4A", weekly_sessions=3, room_type_required="Lecture", strength=60),
    Course("C2", "DAA Lab",           "F1", "CSE-4A", weekly_sessions=2, room_type_required="Lab",     strength=30),
    Course("C3", "DBMS Theory",       "F2", "CSE-4A", weekly_sessions=3, room_type_required="Lecture", strength=60),
    Course("C4", "DBMS Lab",          "F2", "CSE-4A", weekly_sessions=2, room_type_required="Lab",     strength=30),
    Course("C5", "Computer Networks", "F3", "CSE-4A", weekly_sessions=3, room_type_required="Lecture", strength=60),
    Course("C6", "Discrete Maths",    "F6", "CSE-4A", weekly_sessions=2, room_type_required="Lecture", strength=60),

    # CSE-4B
    Course("C7",  "DAA Theory",        "F1", "CSE-4B", weekly_sessions=3, room_type_required="Lecture", strength=58),
    Course("C8",  "DAA Lab",           "F4", "CSE-4B", weekly_sessions=2, room_type_required="Lab",     strength=29),
    Course("C9",  "DBMS Theory",       "F5", "CSE-4B", weekly_sessions=3, room_type_required="Lecture", strength=58),
    Course("C10", "DBMS Lab",          "F5", "CSE-4B", weekly_sessions=2, room_type_required="Lab",     strength=29),
    Course("C11", "Computer Networks", "F3", "CSE-4B", weekly_sessions=3, room_type_required="Lecture", strength=58),
    Course("C12", "Discrete Maths",    "F6", "CSE-4B", weekly_sessions=2, room_type_required="Lecture", strength=58),
]
