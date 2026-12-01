def depth_limited_search(graph, node, goal, limit, path):
    if node == goal:
        return path

    if limit == 0:
        return None

    for neighbor in graph.get(node, []):
        if neighbor not in path:
            result = depth_limited_search(
                graph, neighbor, goal, limit - 1, path + [neighbor]
            )

            if result:
                return result

    return None


def iterative_deepening_search(graph, start, goal):
    depth = 0

    while True:
        result = depth_limited_search(graph, start, goal, depth, [start])

        if result:
            return result

        depth += 1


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

start = input("Enter start node: ")
goal = input("Enter goal node: ")

path = iterative_deepening_search(graph, start, goal)

print("Path found:", path)
print("Depth:", len(path) - 1)