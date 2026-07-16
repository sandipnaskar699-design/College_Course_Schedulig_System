"""
Conflict Detection.

Independently re-verifies the final (timeslot + room) schedule to
guarantee zero conflicts along three axes:
  1. Faculty double-booking   (same faculty, same slot, two sessions)
  2. Student-group clash      (same group, same slot, two sessions)
  3. Room double-booking      (same room, same slot, two sessions)

Time Complexity: O(N log N) using slot-indexed grouping (N = sessions),
versus O(N^2) for a naive pairwise scan.
"""

from collections import defaultdict


def detect_conflicts(assignment, room_allocation, sessions_by_id):
    faculty_map = defaultdict(list)
    group_map = defaultdict(list)
    room_map = defaultdict(list)

    for sid, slot in assignment.items():
        course = sessions_by_id[sid].course
        faculty_map[(course.faculty_id, slot)].append(sid)
        group_map[(course.student_group, slot)].append(sid)
        if sid in room_allocation:
            room_map[(room_allocation[sid].id, slot)].append(sid)

    conflicts = []

    for (faculty_id, slot), sids in faculty_map.items():
        if len(sids) > 1:
            conflicts.append(f"Faculty conflict: {faculty_id} double-booked at {slot} -> {sids}")

    for (group, slot), sids in group_map.items():
        if len(sids) > 1:
            conflicts.append(f"Student group conflict: {group} double-booked at {slot} -> {sids}")

    for (room_id, slot), sids in room_map.items():
        if len(sids) > 1:
            conflicts.append(f"Room conflict: {room_id} double-booked at {slot} -> {sids}")

    return conflicts
