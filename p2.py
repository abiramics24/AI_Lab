import heapq

# Goal state
goal = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)


def manhattan(state):
    distance = 0

    for i, value in enumerate(state):
        if value == 0:
            continue

        goal_index = value - 1

        current_row, current_col = divmod(i, 3)
        goal_row, goal_col = divmod(goal_index, 3)

        distance += abs(current_row - goal_row) + abs(current_col - goal_col)

    return distance


def get_neighbors(state):
    neighbors = []
    zero = state.index(0)

    row, col = divmod(zero, 3)

    moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    for dr, dc in moves:
        new_row = row + dr
        new_col = col + dc

        if 0 <= new_row < 3 and 0 <= new_col < 3:
            new_zero = new_row * 3 + new_col

            new_state = list(state)
            new_state[zero], new_state[new_zero] = new_state[new_zero], new_state[zero]

            neighbors.append(tuple(new_state))

    return neighbors


def astar(start):
    pq = []
    heapq.heappush(pq, (manhattan(start), 0, start))

    visited = set()
    parent = {}

    while pq:
        f, g, state = heapq.heappop(pq)

        if state in visited:
            continue

        visited.add(state)

        if state == goal:
            path = []
            while state in parent:
                path.append(state)
                state = parent[state]

            path.append(start)
            path.reverse()
            return path

        for neighbor in get_neighbors(state):
            if neighbor not in visited:
                parent[neighbor] = state
                new_g = g + 1
                new_f = new_g + manhattan(neighbor)

                heapq.heappush(pq, (new_f, new_g, neighbor))

    return None


def print_board(state):
    for i in range(0, 9, 3):
        print(state[i:i+3])
    print()


# Input
print("Enter the initial state (0 represents the blank):")
start = tuple(map(int, input().split()))

# Solve
path = astar(start)

if path:
    print("Solution found!")
    print("Number of moves:", len(path) - 1)

    for step in path:
        print_board(step)
else:
    print("No solution exists.")