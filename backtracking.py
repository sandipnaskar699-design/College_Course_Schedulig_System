"""
Classroom Allocation via Backtracking.

Once every session has a timeslot (from graph coloring), several
sessions can land on the SAME timeslot (as long as they don't
conflict on faculty/group). Those simultaneous sessions must each be
given a DIFFERENT classroom that satisfies:
  - room_type matches the course's requirement (Lecture / Lab)
  - room capacity >= student strength

This is a Constraint Satisfaction Problem, solved with backtracking:
try a room for a session, recurse to the next session in the same
timeslot, and backtrack (undo) if a later session finds no valid
room left.

Worst-case Time Complexity: O(R^S) per timeslot group, where R = number
of candidate rooms and S = number of simultaneous sessions in that
slot. In practice, constraint propagation (filtering by type/capacity
first) keeps this fast since S and R are both small at any one slot.
"""

from collections import defaultdict
from typing import Dict, List
from models import Classroom, TimeSlot


def group_sessions_by_slot(assignment: Dict[str, TimeSlot]) -> Dict[TimeSlot, List[str]]:
    by_slot = defaultdict(list)
    for session_id, slot in assignment.items():
        by_slot[slot].append(session_id)
    return by_slot


def allocate_rooms(assignment, sessions_by_id, classrooms: List[Classroom]):
    """
    For each timeslot, backtrack over the simultaneous sessions and
    assign each a distinct suitable classroom.

    Returns: dict session_id -> Classroom (or None if unallocated)
    """
    by_slot = group_sessions_by_slot(assignment)
    room_allocation: Dict[str, Classroom] = {}
    unallocated: List[str] = []

    for slot, session_ids in by_slot.items():
        success = _backtrack_slot(session_ids, 0, sessions_by_id,
                                   classrooms, set(), room_allocation)
        if not success:
            # Record whichever sessions in this slot couldn't get a room
            for sid in session_ids:
                if sid not in room_allocation:
                    unallocated.append(sid)

    return room_allocation, unallocated


def _backtrack_slot(session_ids, index, sessions_by_id, classrooms,
                     used_rooms, room_allocation):
    if index == len(session_ids):
        return True  # all sessions in this timeslot successfully placed

    sid = session_ids[index]
    course = sessions_by_id[sid].course

    candidates = [
        r for r in classrooms
        if r.id not in used_rooms
        and r.room_type == course.room_type_required
        and r.capacity >= course.strength
    ]
    # Try smallest suitable room first (better utilisation)
    candidates.sort(key=lambda r: r.capacity)

    for room in candidates:
        room_allocation[sid] = room
        used_rooms.add(room.id)

        if _backtrack_slot(session_ids, index + 1, sessions_by_id,
                            classrooms, used_rooms, room_allocation):
            return True

        # backtrack
        del room_allocation[sid]
        used_rooms.remove(room.id)

    return False
