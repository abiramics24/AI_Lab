import heapq

# Graph with edge costs
graph = {
    'A': [('B', 1), ('C', 3)],
    'B': [('D', 3), ('E', 1)],
    'C': [('F', 2)],
    'D': [],
    'E': [('G', 2)],
    'F': [('G', 1)],
    'G': []
}

# Heuristic values (estimated cost to goal G)
heuristic = {
    'A': 4,
    'B': 3,
    'C': 2,
    'D': 2,
    'E': 1,
    'F': 1,
    'G': 0
}


def astar(start, goal):
    pq = [(heuristic[start], 0, start)]
    parent = {}
    visited = set()

    while pq:
        f, g, node = heapq.heappop(pq)

        if node in visited:
            continue

        visited.add(node)

        if node == goal:
            path = []
            while node in parent:
                path.append(node)
                node = parent[node]
            path.append(start)
            path.reverse()
            return path, g

        for neighbor, cost in graph[node]:
            if neighbor not in visited:
                new_g = g + cost
                new_f = new_g + heuristic[neighbor]

                parent[neighbor] = node
                heapq.heappush(pq, (new_f, new_g, neighbor))

    return None, None


start = input("Enter start node: ").upper()
goal = input("Enter goal node: ").upper()

path, cost = astar(start, goal)

if path:
    print("Path:", path)
    print("Total cost:", cost)
else:
    print("No path found.")