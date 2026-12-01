
import matplotlib.pyplot as plt

def plot_3d(coordinates, graph, start, goal, dijkstra_path, astar_path):

    fig = plt.figure(figsize=(12, 9))
    ax = fig.add_subplot(111, projection="3d")

    for source in graph:
        for neighbor, distance in graph[source]:

            x1, y1, z1 = coordinates[source]
            x2, y2, z2 = coordinates[neighbor]

            ax.plot(
                [x1, x2],
                [y1, y2],
                [z1, z2],
                color="gray",
                alpha=0.3
            )

    for star in coordinates:

        x, y, z = coordinates[star]

        ax.scatter(x, y, z, color="blue", s=35)

      
        ax.text(x, y, z, star, fontsize=7)

    if dijkstra_path is not None:

        x = [coordinates[star][0] for star in dijkstra_path]
        y = [coordinates[star][1] for star in dijkstra_path]
        z = [coordinates[star][2] for star in dijkstra_path]

        ax.plot(
            x, y, z,
            color="red",
            linewidth=3,
            marker="o",
            label="Dijkstra Path"
        )

    if astar_path is not None:

        x = [coordinates[star][0] for star in astar_path]
        y = [coordinates[star][1] for star in astar_path]
        z = [coordinates[star][2] for star in astar_path]

        ax.plot(
            x, y, z,
            color="green",
            linewidth=3,
            marker="o",
            label="A* Path"
        )

    x, y, z = coordinates[start]

    ax.scatter(
        x, y, z,
        color="lime",
        s=150,
        marker="*",
        label="Start"
    )

    x, y, z = coordinates[goal]

    ax.scatter(
        x, y, z,
        color="black",
        s=120,
        marker="X",
        label="Goal"
    )

    ax.set_xlabel("X Coordinate")
    ax.set_ylabel("Y Coordinate")
    ax.set_zlabel("Z Coordinate")

    ax.set_title("3D Star Map: " + start + " to " + goal)

    ax.legend()

    plt.tight_layout()
    plt.show()
