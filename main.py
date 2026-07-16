"""
College Course Scheduling System — Main Driver
DAA Mini Project | Group 5 | Semester IV, B.Tech CSE

Pipeline:
  1. Load Faculty / Classroom / Course data
  2. Build conflict graph over course sessions
  3. Assign timeslots via Graph Coloring (Welsh-Powell)
  4. Allocate classrooms via Backtracking (CSP)
  5. Independently verify zero conflicts
  6. Emit: weekly_timetable.csv, weekly_timetable.txt, conflict_report.txt
"""

import csv
import time
from collections import defaultdict

from data import FACULTY, CLASSROOMS, COURSES
from models import DAYS, PERIODS
from graph_coloring import build_sessions, build_conflict_graph, welsh_powell_coloring
from backtracking import allocate_rooms
from conflict_detector import detect_conflicts


def main():
    faculty_by_id = {f.id: f for f in FACULTY}

    # ---- Step 1: Build sessions & conflict graph ----
    t0 = time.perf_counter()
    nodes = build_sessions(COURSES)
    sessions_by_id = {n.session_id: n for n in nodes}
    graph = build_conflict_graph(nodes)
    t1 = time.perf_counter()

    # ---- Step 2: Graph Coloring -> timeslot assignment ----
    assignment = welsh_powell_coloring(nodes, graph)
    t2 = time.perf_counter()

    # ---- Step 3: Backtracking -> classroom allocation ----
    room_allocation, unallocated = allocate_rooms(assignment, sessions_by_id, CLASSROOMS)
    t3 = time.perf_counter()

    # ---- Step 4: Conflict detection (independent verification) ----
    conflicts = detect_conflicts(assignment, room_allocation, sessions_by_id)
    t4 = time.perf_counter()

    # ---- Report: timing / complexity numbers ----
    print("=== College Course Scheduling System ===")
    print(f"Total sessions (nodes)      : {len(nodes)}")
    print(f"Total conflict edges        : {sum(len(v) for v in graph.values()) // 2}")
    print(f"Timeslots used / available  : {len(set(assignment.values()))} / {len(DAYS)*len(PERIODS)}")
    print(f"Unallocated sessions (rooms): {len(unallocated)}")
    print(f"Conflicts detected          : {len(conflicts)}")
    print()
    print(f"Graph build time            : {(t1-t0)*1000:.3f} ms")
    print(f"Graph coloring time         : {(t2-t1)*1000:.3f} ms")
    print(f"Backtracking allocation time: {(t3-t2)*1000:.3f} ms")
    print(f"Conflict verification time  : {(t4-t3)*1000:.3f} ms")

    # ---- Build weekly timetable grid, split by student group ----
    groups = sorted(set(c.student_group for c in COURSES))
    grid = {g: {d: {p: "" for p in PERIODS} for d in DAYS} for g in groups}

    for sid, slot in assignment.items():
        course = sessions_by_id[sid].course
        room = room_allocation.get(sid)
        room_txt = room.id if room else "NO-ROOM"
        cell = f"{course.name} [{faculty_by_id[course.faculty_id].name.split()[-1]}] ({room_txt})"
        grid[course.student_group][slot.day][slot.period] = cell

    # ---- Write CSV timetable (one section per group) ----
    with open("weekly_timetable.csv", "w", newline="") as f:
        writer = csv.writer(f)
        for g in groups:
            writer.writerow([f"Group: {g}"])
            writer.writerow(["Day/Period"] + [f"P{p}" for p in PERIODS])
            for d in DAYS:
                writer.writerow([d] + [grid[g][d][p] or "-" for p in PERIODS])
            writer.writerow([])

    # ---- Write human-readable TXT timetable ----
    with open("weekly_timetable.txt", "w") as f:
        for g in groups:
            f.write(f"\n{'='*90}\nWEEKLY TIMETABLE — {g}\n{'='*90}\n")
            header = f"{'Day':<6}" + "".join(f"{'P'+str(p):<22}" for p in PERIODS)
            f.write(header + "\n" + "-"*len(header) + "\n")
            for d in DAYS:
                row = f"{d:<6}"
                for p in PERIODS:
                    cell = grid[g][d][p] or "--"
                    row += f"{cell:<22}"
                f.write(row + "\n")

    # ---- Write conflict report ----
    with open("conflict_report.txt", "w") as f:
        f.write("COLLEGE COURSE SCHEDULING SYSTEM — CONFLICT REPORT\n")
        f.write("="*60 + "\n\n")
        f.write(f"Total sessions scheduled : {len(nodes)}\n")
        f.write(f"Conflicts detected        : {len(conflicts)}\n")
        f.write(f"Unallocated sessions      : {len(unallocated)}\n\n")
        if conflicts:
            f.write("Details:\n")
            for c in conflicts:
                f.write(f"  - {c}\n")
        else:
            f.write("RESULT: Zero scheduling conflicts. Timetable is fully consistent.\n")
        if unallocated:
            f.write("\nUnallocated sessions (no suitable free room found):\n")
            for sid in unallocated:
                f.write(f"  - {sid}\n")

    print("\nFiles written: weekly_timetable.csv, weekly_timetable.txt, conflict_report.txt")


if __name__ == "__main__":
    main()
