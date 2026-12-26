
# EXPERIMENT 2
# RULE-BASED REACTIVE AGENT VS DELIBERATIVE AGENT
# Smart Campus Navigation System

from collections import deque
from campus_map import SCENARIOS, find_locations, is_walkable

MOVEMENTS = [
    ("RIGHT", 0, 1),
    ("DOWN", 1, 0),
    ("LEFT", 0, -1),
    ("UP", -1, 0)
]


# ------------------------------------------------
# COMMON DISPLAY FUNCTION
# ------------------------------------------------

def display_map(grid, path=None):

    result = [list(row) for row in grid]

    if path:
        for r, c in path:
            if result[r][c] not in ["A", "C", "L"]:
                result[r][c] = "*"

    for row in result:
        print(" ".join(row))


# ------------------------------------------------
# AGENT 1: RULE-BASED REACTIVE AGENT
# ------------------------------------------------

def reactive_agent(grid, start, goal):

    current = start
    visited = {current}
    trace = []
    route = [current]

    print("\nREACTIVE AGENT DECISION TRACE")

    while current != goal:

        selected_move = None
        selected_position = None

        # Apply rules in priority order
        for name, dr, dc in MOVEMENTS:

            nxt = (current[0] + dr, current[1] + dc)

            if is_walkable(grid, nxt) and nxt not in visited:

                selected_move = name
                selected_position = nxt
                break

        if selected_position is None:

            trace.append(
                f"At {current}: No unvisited safe neighbour available."
            )

            print(trace[-1])
            return None, trace

        decision = (
            f"At {current}: Selected {selected_move} "
            f"to {selected_position}."
        )

        trace.append(decision)
        print(decision)

        current = selected_position
        visited.add(current)
        route.append(current)

    print("Reactive agent reached the classroom.")

    return route, trace


# ------------------------------------------------
# AGENT 2: DELIBERATIVE AGENT
# ------------------------------------------------

def deliberative_agent(grid, start, goal):

    queue = deque([start])

    parent = {start: None}
    explored = []

    print("\nDELIBERATIVE AGENT PLANNING")

    # Plan the complete route using BFS
    while queue:

        current = queue.popleft()
        explored.append(current)

        if current == goal:
            break

        for name, dr, dc in MOVEMENTS:

            nxt = (current[0] + dr, current[1] + dc)

            if is_walkable(grid, nxt) and nxt not in parent:

                parent[nxt] = current
                queue.append(nxt)

    # Check whether the goal was reached
    if goal not in parent:

        print("Planning failed: Classroom is unreachable.")
        return None, explored

    # Reconstruct planned route
    path = []
    current = goal

    while current is not None:

        path.append(current)
        current = parent[current]

    path.reverse()

    print("Complete route planned successfully.")

    for i in range(len(path) - 1):

        current = path[i]
        nxt = path[i + 1]

        print(
            f"Step {i + 1}: Move from {current} to {nxt}."
        )

    print("Deliberative agent reached the classroom.")

    return path, explored


# ------------------------------------------------
# PERFORMANCE COMPARISON
# ------------------------------------------------

def run_experiment():

    for scenario_name, grid in SCENARIOS.items():

        start, goal, library = find_locations(grid)

        print("\n" + "=" * 65)
        print("SCENARIO:", scenario_name)
        print("=" * 65)

        print("\nSTARTING CAMPUS MAP:")
        display_map(grid)

        # Run reactive agent
        print("\n" + "-" * 45)
        print("AGENT 1: REACTIVE AGENT")
        print("-" * 45)

        reactive_path, reactive_trace = reactive_agent(
            grid, start, goal
        )

        print("\nReactive route:")
        print(reactive_path)

        print("Reactive decisions:", len(reactive_trace))

        print("\nReactive route visualization:")
        display_map(grid, reactive_path)

        # Run deliberative agent
        print("\n" + "-" * 45)
        print("AGENT 2: DELIBERATIVE AGENT")
        print("-" * 45)

        planned_path, explored = deliberative_agent(
            grid, start, goal
        )

        print("\nDeliberative route:")
        print(planned_path)

        print("Planning explored cells:", len(explored))

        print("\nDeliberative route visualization:")
        display_map(grid, planned_path)

        # Compare both agents
        print("\n" + "-" * 45)
        print("FINAL PERFORMANCE COMPARISON")
        print("-" * 45)

        print(
            "Reactive success:",
            reactive_path is not None
        )

        print(
            "Deliberative success:",
            planned_path is not None
        )

        print(
            "Reactive steps:",
            len(reactive_path) - 1
            if reactive_path else "No route"
        )

        print(
            "Deliberative steps:",
            len(planned_path) - 1
            if planned_path else "No route"
        )

        print(
            "Reactive decisions:",
            len(reactive_trace)
        )

        print(
            "Deliberative planning explored:",
            len(explored)
        )


# ------------------------------------------------
# MAIN PROGRAM
# ------------------------------------------------

if __name__ == "__main__":

    run_experiment()