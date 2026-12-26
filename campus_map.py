
# SMART CAMPUS NAVIGATION
# Common environment for both experiments

# Symbols:
# A = Agent starting position
# C = Classroom (goal)
# B = Building / blocked area
# L = Library waypoint
# . = Free walking path


# SCENARIO 1: Normal campus
NORMAL_CAMPUS = [
    "A......",
    ".B.B.B.",
    ".B...B.",
    "..LB...",
    "BB.B.B.",
    ".....B.",
    ".BBB..C"
]


# SCENARIO 2: Construction zone
# A blocked path forces the agent to find an alternative route.
CONSTRUCTION_CAMPUS = [
    "A.B....",
    ".B.B.B.",
    ".B...B.",
    "..LB...",
    "BB.B.B.",
    ".....B.",
    ".BBB..C"
]


# SCENARIO 3: Classroom inaccessible
# The classroom is surrounded by blocked cells and cannot be reached.
BLOCKED_CAMPUS = [
    "A......",
    ".B.B.B.",
    ".B...B.",
    "..LB...",
    "BB.B.B.",
    ".....BB",
    ".BBBBBC"
]


# Store all scenarios in one dictionary
SCENARIOS = {
    "Normal Campus": NORMAL_CAMPUS,
    "Construction Zone": CONSTRUCTION_CAMPUS,
    "Blocked Classroom": BLOCKED_CAMPUS
}


# Display campus map
def display_campus(grid):

    for row in grid:
        print(" ".join(row))


# Find agent, classroom and library positions
def find_locations(grid):

    start = None
    goal = None
    library = None

    for r in range(len(grid)):
        for c in range(len(grid[r])):

            if grid[r][c] == "A":
                start = (r, c)

            elif grid[r][c] == "C":
                goal = (r, c)

            elif grid[r][c] == "L":
                library = (r, c)

    return start, goal, library


# Check whether a position is walkable
def is_walkable(grid, position):

    r, c = position

    return (
        0 <= r < len(grid)
        and 0 <= c < len(grid[0])
        and grid[r][c] != "B"
    )


# Test the campus environment
if __name__ == "__main__":

    for name, grid in SCENARIOS.items():

        print("\n" + "=" * 40)
        print(name)
        print("=" * 40)

        display_campus(grid)

        start, goal, library = find_locations(grid)

        print("Agent Start:", start)
        print("Classroom:", goal)
        print("Library:", library)
