
# EXPERIMENT 1
# GREEDY SEARCH VS BREADTH FIRST SEARCH
# Smart Campus Navigation Agent

import heapq
from collections import deque
from campus_map import SCENARIOS, find_locations, is_walkable

# Possible movements
MOVEMENTS = [
    ("RIGHT", 0, 1),
    ("DOWN", 1, 0),
    ("LEFT", 0, -1),
    ("UP", -1, 0)
]


# Calculate Manhattan distance
def heuristic(position, goal):

    return (
        abs(position[0] - goal[0])
        + abs(position[1] - goal[1])
    )


# Reconstruct path using parent information
def reconstruct_path(parent, goal):

    path = []
    current = goal

    while current is not None:
        path.append(current)
        current = parent[current]

    return path[::-1]


# GREEDY BEST-FIRST SEARCH
def greedy_search(grid, start, goal):

    priority_queue = []
    counter = 0

    heapq.heappush(
        priority_queue,
        (heuristic(start, goal), counter, start)
    )

    parent = {start: None}
    explored = []

    while priority_queue:

        _, _, current = heapq.heappop(priority_queue)

        if current in explored:
            continue

        explored.append(current)

        if current == goal:
            return reconstruct_path(parent, goal), explored

        for name, dr, dc in MOVEMENTS:

            nxt = (current[0] + dr, current[1] + dc)

            if is_walkable(grid, nxt) and nxt not in parent:

                parent[nxt] = current
                counter += 1

                priority = heuristic(nxt, goal)

                heapq.heappush(
                    priority_queue,
                    (priority, counter, nxt)
                )

    return None, explored


# BREADTH FIRST SEARCH
def bfs_search(grid, start, goal):

    queue = deque([start])

    parent = {start: None}
    explored = []

    while queue:

        current = queue.popleft()
        explored.append(current)

        if current == goal:
            return reconstruct_path(parent, goal), explored

        for name, dr, dc in MOVEMENTS:

            nxt = (current[0] + dr, current[1] + dc)

            if is_walkable(grid, nxt) and nxt not in parent:

                parent[nxt] = current
                queue.append(nxt)

    return None, explored


# DISPLAY THE SELECTED ROUTE
def display_path(grid, path):

    result = [list(row) for row in grid]

    if path is not None:

        for r, c in path:

            if result[r][c] not in ["A", "C", "L"]:
                result[r][c] = "*"

    for row in result:
        print(" ".join(row))


# COMPARE BOTH SEARCH METHODS
def run_experiment():

    for scenario_name, grid in SCENARIOS.items():

        start, goal, library = find_locations(grid)

        print("\n" + "=" * 55)
        print("SCENARIO:", scenario_name)
        print("=" * 55)

        print("\nSTARTING CAMPUS MAP:")
        display_path(grid, None)

        # Greedy Search
        print("\n--- GREEDY BEST-FIRST SEARCH ---")

        greedy_path, greedy_explored = greedy_search(
            grid, start, goal
        )

        print("Route:", greedy_path)
        print("Steps:",
              len(greedy_path) - 1 if greedy_path else "No route")
        print("Explored cells:", len(greedy_explored))

        print("\nGreedy route visualization:")
        display_path(grid, greedy_path)

        # BFS
        print("\n--- BREADTH FIRST SEARCH ---")

        bfs_path, bfs_explored = bfs_search(
            grid, start, goal
        )

        print("Route:", bfs_path)
        print("Steps:",
              len(bfs_path) - 1 if bfs_path else "No route")
        print("Explored cells:", len(bfs_explored))

        print("\nBFS route visualization:")
        display_path(grid, bfs_path)

        # Comparison
        print("\n--- PERFORMANCE COMPARISON ---")

        print("Greedy success:", greedy_path is not None)
        print("BFS success:", bfs_path is not None)

        print("Greedy explored:", len(greedy_explored))
        print("BFS explored:", len(bfs_explored))

        if greedy_path and bfs_path:

            print("Greedy path length:", len(greedy_path) - 1)
            print("BFS path length:", len(bfs_path) - 1)

            if len(greedy_path) == len(bfs_path):
                print("Both found paths of equal length.")
            else:
                print("BFS found a shorter path.")


# MAIN PROGRAM
if __name__ == "__main__":
    run_experiment()
