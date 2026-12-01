# Graph
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F', 'G'],
    'D': [],
    'E': [],
    'F': [],
    'G': []
}

# Heuristic values (lower value = closer to goal)
heuristic = {
    'A': 6,
    'B': 4,
    'C': 5,
    'D': 3,
    'E': 2,
    'F': 4,
    'G': 0
}


def hill_climbing(start, goal):
    current = start
    path = [current]

    while current != goal:
        neighbors = graph[current]

        if not neighbors:
            break

        best = min(neighbors, key=lambda node: heuristic[node])

        if heuristic[best] >= heuristic[current]:
            print("No better neighbor found!")
            break

        current = best
        path.append(current)

    if current == goal:
        print("Goal reached!")

    return path


start = input("Enter start node: ").upper()
goal = input("Enter goal node: ").upper()

path = hill_climbing(start, goal)

print("Path:", path)