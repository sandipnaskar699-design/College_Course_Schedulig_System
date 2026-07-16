"""
Timeslot assignment via Graph Coloring.

Each weekly session of a course is a NODE in a conflict graph.
Two sessions are connected by an EDGE if they cannot share the same
timeslot, i.e. if they share the same faculty OR the same student group.

Assigning timeslots = assigning "colors" to nodes such that no two
adjacent nodes share a color. This is the classic Graph Coloring
formulation used for timetabling.

We use the Welsh-Powell greedy heuristic:
  1. Sort nodes by degree (most constrained / most conflicts first).
  2. Assign each node the lowest-indexed color not used by its
     already-colored neighbours.

Time Complexity: O(V^2) for graph construction (pairwise conflict
check) + O(V^2) for greedy coloring in the worst case => O(V^2)
overall, where V = total number of course sessions.
"""

from dataclasses import dataclass
from typing import Dict, List
from models import Course, TimeSlot, all_timeslots


@dataclass
class SessionNode:
    session_id: str      # e.g. "C1-1", "C1-2" for course C1's sessions
    course: Course


def build_sessions(courses: List[Course]) -> List[SessionNode]:
    """Expand each course into N session nodes based on weekly_sessions."""
    nodes = []
    for c in courses:
        for i in range(1, c.weekly_sessions + 1):
            nodes.append(SessionNode(f"{c.id}-{i}", c))
    return nodes


def build_conflict_graph(nodes: List[SessionNode]) -> Dict[str, List[str]]:
    """
    Build an adjacency list. Two sessions conflict if:
      - they belong to the same course (a course can't run two
        sessions simultaneously with itself), OR
      - they share the same faculty (a teacher can't be in two
        places at once), OR
      - they share the same student group (students can't attend
        two classes at once).
    """
    graph: Dict[str, List[str]] = {n.session_id: [] for n in nodes}
    for i in range(len(nodes)):
        for j in range(i + 1, len(nodes)):
            a, b = nodes[i], nodes[j]
            same_course = a.course.id == b.course.id
            same_faculty = a.course.faculty_id == b.course.faculty_id
            same_group = a.course.student_group == b.course.student_group
            if same_course or same_faculty or same_group:
                graph[a.session_id].append(b.session_id)
                graph[b.session_id].append(a.session_id)
    return graph


def welsh_powell_coloring(nodes: List[SessionNode],
                           graph: Dict[str, List[str]]) -> Dict[str, TimeSlot]:
    """
    Greedy Welsh-Powell coloring. Colors = available weekly timeslots.
    Returns a mapping session_id -> TimeSlot.
    """
    slots = all_timeslots()  # ordered list acting as "color palette"

    # Sort session nodes by degree (descending) — most-constrained first
    ordered = sorted(nodes, key=lambda n: len(graph[n.session_id]), reverse=True)

    assignment: Dict[str, TimeSlot] = {}

    for node in ordered:
        used_slots = {
            assignment[neighbor]
            for neighbor in graph[node.session_id]
            if neighbor in assignment
        }
        for slot in slots:
            if slot not in used_slots:
                assignment[node.session_id] = slot
                break
        else:
            raise RuntimeError(
                f"No free timeslot available for session {node.session_id} "
                f"— increase available periods/days."
            )

    return assignment
