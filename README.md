# College Course Scheduling System

**DAA Mini Project (PCC-CS404) — Group 5**
B.Tech CSE, Semester IV

Automated timetable generator that assigns conflict-free timeslots to
course sessions and allocates classrooms, using:
- **Graph Coloring** (Welsh-Powell greedy heuristic) → timeslot assignment
- **Backtracking (CSP)** → classroom allocation
- **Hash-based conflict detection** → independent verification pass

## Problem Statement
Preparing academic timetables manually is difficult due to multiple
constraints: faculty availability, classroom availability, lab
scheduling, and the need for zero timetable conflicts. This system
automates the process.

## Project Structure
```
college_scheduler/
├── models.py              # Faculty, Classroom, Course, TimeSlot data models
├── data.py                # Sample dataset (edit this with real data)
├── graph_coloring.py       # Conflict graph + Welsh-Powell coloring
├── backtracking.py         # Classroom allocation via backtracking
├── conflict_detector.py    # Independent conflict verification
├── main.py                 # Orchestrates the full pipeline
├── COMPLEXITY_ANALYSIS.md  # Time/space complexity write-up
└── README.md
```

## How to Run
Requires Python 3.8+ (standard library only, no dependencies).

```bash
python3 main.py
```

This prints a performance summary to the console and writes:
- `weekly_timetable.csv` — machine-readable timetable, per student group
- `weekly_timetable.txt` — human-readable timetable, per student group
- `conflict_report.txt` — conflict/allocation verification report

## Customizing for Your Own Data
Edit `data.py`:
- `FACULTY` — list of `Faculty(id, name, department)`
- `CLASSROOMS` — list of `Classroom(id, capacity, room_type)`
- `COURSES` — list of `Course(id, name, faculty_id, student_group, weekly_sessions, room_type_required, strength)`

`models.py` defines the working week (`DAYS`, `PERIODS`) — extend these
if you need more days/periods than the default 5 days × 6 periods.

## Algorithm Summary
1. **Session expansion** — each course is split into N session nodes based on its weekly session count.
2. **Conflict graph** — an edge is added between two sessions if they share a faculty member or a student group.
3. **Graph coloring** — timeslots are assigned greedily (Welsh-Powell), most-constrained sessions first, so no two conflicting sessions ever land in the same slot.
4. **Backtracking room allocation** — for sessions that land in the same timeslot (which is fine, since they don't conflict), a backtracking search assigns each a distinct room matching required type and capacity.
5. **Conflict detection** — a final hash-map-based pass independently confirms zero double-bookings across faculty, student groups, and rooms.

See `COMPLEXITY_ANALYSIS.md` for full Big-O analysis of each phase.

## Deliverables (per DAA Mini Project guidelines)
- ✅ Working Software (this codebase)
- ✅ Source Code
- ✅ Weekly Timetable (`weekly_timetable.csv` / `.txt`)
- ✅ Conflict Report (`conflict_report.txt`)
- ✅ Complexity Analysis (`COMPLEXITY_ANALYSIS.md`)

## Group 5 Members
Shubham Tiwari · Mijan Khan · Sandip Naskar · Samyak Shaw · Sushmita Mondal
