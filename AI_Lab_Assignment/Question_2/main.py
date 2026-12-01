
import math
import heapq


# Node State Class
class State:
    def __init__(self, node_id, parent, g, f):
        self.node_id = node_id
        self.parent = parent
        self.g = g
        self.f = f

    # Compare states using f value
    def __lt__(self, other):
        return self.f < other.f


def heuristic(node, goal, coords):
    x1, y1 = coords[node]
    x2, y2 = coords[goal]

    return math.sqrt((x1 - x2)**2 + (y1 - y2)**2)


# A* Search Algorithm
def astar(adjlist, coords, start_node, goal_node):

    # Create starting state
    start_state = State(
        start_node,
        None,
        0,
        heuristic(start_node, goal_node, coords)
    )

    # Create Min Priority Queue
    minQ = []
    heapq.heappush(minQ, start_state)

    # Store best actual distance
    best_g = {start_node: 0}

    # Main A* loop
    while len(minQ) > 0:

        current = heapq.heappop(minQ)

        if current.g > best_g[current.node_id]:
            continue

        if current.node_id == goal_node:

            path = []
            state = current

            while state is not None:
                path.append(state.node_id)
                state = state.parent

            path.reverse()

            return path, current.g

        # Explore neighbors
        for neighbor, cost in adjlist[current.node_id]:

            new_g = current.g + cost

            # Check for a better path
            if neighbor not in best_g or new_g < best_g[neighbor]:

                best_g[neighbor] = new_g

                new_f = new_g + heuristic(neighbor, goal_node, coords)

                # Create new state
                new_state = State(neighbor, current, new_g, new_f)

                # Add to priority queue
                heapq.heappush(minQ, new_state)

    return None, None



with open(r"D:\Python\AI_Lab_Assignment\Question_2\input.txt", "r") as file:

    # Read vertices
    V = int(file.readline().strip())

    coords = {}
    adjlist = {}

    for i in range(V):

        row = file.readline().split()

        node = row[0]
        x = float(row[1])
        y = float(row[2])

        coords[node] = (x, y)
        adjlist[node] = []

    # Read edges
    E = int(file.readline().strip())

    for i in range(E):

        row = file.readline().split()

        source = row[0]
        destination = row[1]
        cost = float(row[2])

        adjlist[source].append((destination, cost))

    # Read start and goal
    start_node = file.readline().strip()
    goal_node = file.readline().strip()


# Run A* Search
path, total_cost = astar(adjlist, coords, start_node, goal_node)


# Print Result
if path is None:

    print("No path found")

else:

    print("Solution path", "-".join(path))
    print("Solution cost", f"{total_cost:g}")
