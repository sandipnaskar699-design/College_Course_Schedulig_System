"""
College Course Scheduling System
Core data models: Faculty, Classroom, Course, TimeSlot
"""

from dataclasses import dataclass, field
from typing import List


@dataclass
class Faculty:
    id: str
    name: str
    department: str


@dataclass
class Classroom:
    id: str
    capacity: int
    room_type: str  # "Lecture" or "Lab"


@dataclass
class Course:
    id: str
    name: str
    faculty_id: str
    student_group: str   # e.g. "CSE-4A" -- a batch/section
    weekly_sessions: int  # number of 1-hour sessions per week
    room_type_required: str  # "Lecture" or "Lab"
    strength: int  # number of students, for capacity matching


# 5 working days x 6 periods/day = 30 slots available per room
DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri"]
PERIODS = list(range(1, 7))  # Period 1..6


@dataclass
class TimeSlot:
    day: str
    period: int

    def __hash__(self):
        return hash((self.day, self.period))

    def __eq__(self, other):
        return self.day == other.day and self.period == other.period

    def __repr__(self):
        return f"{self.day}-P{self.period}"


def all_timeslots() -> List[TimeSlot]:
    return [TimeSlot(d, p) for d in DAYS for p in PERIODS]
