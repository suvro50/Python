import csv
import math
import time
import heapq
from show import plot_3d


COORDINATES_FILE = r"D:\Python\AI_Lab_Assignment\Question_1\Coordinates.csv"
DISTANCES_FILE = r"D:\Python\AI_Lab_Assignment\Question_1\distances.csv"

coordinates = {}
with open(COORDINATES_FILE,newline="", encoding="utf-8-sig") as file:
    reader = csv.reader(file)
    next(reader)   # Skip row Header

    for row in reader:
        if len(row) == 0:
            continue  
        name = row[0].strip() # store star name's with remove extra white space
        x = int(row[1]) 
        y = int(row[2])
        z = int(row[3]) 
        coordinates[name] = (x, y, z)


graph = {} 
for star in coordinates:
    graph[star] = []  # Save Star name's in grpah


with open(DISTANCES_FILE, newline="", encoding="utf-8-sig") as file:
    reader = csv.reader(file)

    for row in reader:
        if len(row) == 0:
            continue  
        source = row[0].strip()
        destination = row[1].strip()
        distance = int(row[2])
        graph[source].append((destination, distance))


def straight_line_distance(star1, star2): 
    x1, y1, z1 = coordinates[star1]
    x2, y2, z2 = coordinates[star2]
    return math.sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2 + (z1 - z2) ** 2)


def find_path(start, goal, use_astar):
    start_time = time.perf_counter()

    queue = [(0, 0, start)]  # Priority,g(n),start

    best_distance = {start: 0}    # Store g(n)
    came_from = {start: None}   # Node : Parent
    finished = set()  # Store already Processed Nodes
    stars_checked = 0   # Count total star       

    while len(queue) > 0:
        priority, distance_so_far, current = heapq.heappop(queue) # POP-> Priority,g(n),current

        if current in finished: # Skip already processed Nodes
            continue 
        finished.add(current)
        stars_checked += 1

      
        if current == goal:
            path = []
            star = goal
            while star is not None:
                path.append(star) # add star in path
                star = came_from[star]
            path.reverse() # reverse the path in correct order

            end_time = time.perf_counter()
            return path, distance_so_far, stars_checked, end_time - start_time

         #else part
        for neighbor, edge_distance in graph[current]:
            new_distance = distance_so_far + edge_distance

            if neighbor not in best_distance or new_distance < best_distance[neighbor]:
                best_distance[neighbor] = new_distance
                came_from[neighbor] = current  # Update Parent

                if use_astar:
                    priority = new_distance + straight_line_distance(neighbor, goal)
                else:
                    priority = new_distance

                heapq.heappush(queue, (priority, new_distance, neighbor))

    # if can not enter main while loop
    end_time = time.perf_counter()
    return None, None, stars_checked, end_time - start_time



def average_time_ms(start, goal, use_astar):
    runs = 1000
    begin = time.perf_counter()
    for i in range(runs):
        find_path(start, goal, use_astar) 
    end = time.perf_counter()
    return (end - begin) / runs * 1000   #Convert Milliseconds



def show_result(name, result, avg_time):
    path, total, checked, seconds = result   # path , total distance ,total star, time
    print(name,":\n")
    if path is None:
        print("  Could NOT reach the destination.")
    else:
        print("  Path          :", " -> ".join(path))
        print("  Total distance:", total)
    print("  Stars checked :", checked)
    print("  Average time  :", round(avg_time, 4), "ms (average of 1000 runs)")


def compare(start, goal):

    print("From", start, "to", goal + ":")

    dijkstra_result = find_path(start, goal, use_astar=False)
    astar_result = find_path(start, goal, use_astar=True)

    dijkstra_time = average_time_ms(start, goal, False)
    astar_time = average_time_ms(start, goal, True)

    show_result("DIJKSTRA", dijkstra_result, dijkstra_time)
    show_result("A*", astar_result, astar_time)

    plot_3d(
        coordinates,
        graph,
        start,
        goal,
        dijkstra_result[0],
        astar_result[0]
    )
    print()

compare("New star","serius")
compare("Sun", "vega")
compare("TRAPPIST-1", "55 Cancri")