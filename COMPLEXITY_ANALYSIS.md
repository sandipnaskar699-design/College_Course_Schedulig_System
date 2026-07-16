# Complexity Analysis — College Course Scheduling System

**Course:** Design and Analysis of Algorithms (PCC-CS404)
**Project:** College Course Scheduling System (Group 5)

## 1. Problem Formulation

The timetabling problem is modeled as a **Graph Coloring** problem:

- **Node** = one weekly session of a course
- **Edge** = a conflict between two sessions (they share a faculty member OR a student group, so they cannot run at the same time)
- **Color** = a timeslot (Day, Period)

A valid timetable is a **proper coloring** of the conflict graph — no two adjacent nodes (conflicting sessions) share a color (timeslot).

Room allocation is then solved as a separate **Constraint Satisfaction Problem (CSP)** using **Backtracking**, since multiple non-conflicting sessions can legally share a timeslot but must not share a room.

## 2. Algorithms Used and Their Complexity

### 2.1 Conflict Graph Construction
Pairwise comparison of all session nodes.
- **Time Complexity:** O(V²), where V = number of course sessions
- **Space Complexity:** O(V + E), where E = number of conflict edges

### 2.2 Graph Coloring — Welsh-Powell Greedy Heuristic
1. Sort nodes by degree (descending) — O(V log V)
2. For each node, scan its neighbours' used colors and pick the lowest free one — O(V·Δ) where Δ = maximum degree (≤ V)

- **Time Complexity:** O(V²) worst case
- **Note:** Graph coloring is **NP-Hard** in general (deciding if a graph is k-colorable is NP-Complete). The Welsh-Powell greedy method is a polynomial-time **heuristic** — it does not guarantee the theoretical minimum number of colors (timeslots), but produces a good, usable solution efficiently, which is standard practice for real-world timetabling.

### 2.3 Classroom Allocation — Backtracking
For each timeslot, sessions occurring simultaneously are assigned distinct suitable rooms via backtracking search.
- **Time Complexity:** O(Rᴷ) worst case per timeslot, where R = candidate rooms and K = sessions in that timeslot (both small in practice — bounded by room count and daily load, not V)
- Filtering candidates by room type and capacity **before** recursing (constraint propagation) drastically prunes the search tree in practice, making real-world runtime near-linear.

### 2.4 Conflict Detection (Verification Pass)
Groups all sessions by (faculty, slot), (group, slot), and (room, slot) using hash maps.
- **Time Complexity:** O(V) using hashing (vs. O(V²) for a naive pairwise re-check)

## 3. Overall System Complexity

| Phase                     | Time Complexity | Bottleneck |
|---------------------------|------------------|------------|
| Graph construction        | O(V²)            | Pairwise conflict checks |
| Graph coloring (Welsh-Powell) | O(V²)        | Neighbour color scan |
| Backtracking room allocation | O(Rᴷ) per slot  | Simultaneous sessions per slot |
| Conflict verification     | O(V)             | Hash-map grouping |
| **Overall**                | **O(V²)**        | Graph construction / coloring dominate |

where V = total weekly course sessions across all groups (30 in the sample dataset).

## 4. Why Graph Coloring + Backtracking (and not brute force)?

A brute-force assignment of all V sessions to all T timeslots would be O(Tᵛ) — computationally infeasible even for small V (e.g., 30 sessions × 30 slots ≈ 30³⁰ possibilities). Graph coloring reduces this to a well-studied polynomial-time-heuristic problem by exploiting the *structure* of the conflicts (most session pairs don't conflict at all), and backtracking is only invoked on the small, tightly-constrained sub-problem of room allocation within a single timeslot — not the whole schedule. This combination keeps the system practical for real institutional timetable sizes (hundreds of sessions).

## 5. Empirical Performance (Sample Dataset)

Sample run: 12 courses, 30 total weekly sessions, 6 faculty, 4 classrooms, 2 student groups.

- Graph build: sub-millisecond
- Coloring: sub-millisecond
- Backtracking allocation: sub-millisecond
- Result: **0 conflicts**, **0 unallocated sessions**, 15 of 30 available timeslots used

(Exact timings are printed by `main.py` on each run and vary slightly by machine.)
