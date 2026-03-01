import heapq

# Simulated network with congestion as cost
network = {
    'A': {'B': 4, 'C': 7},
    'B': {'A': 4, 'C': 1, 'D': 5},
    'C': {'A': 7, 'B': 1, 'D': 2},
    'D': {'B': 5, 'C': 2}
}

def find_best_path(start, end):
    queue = [(0, start, [])]  # (total_cost, current_node, path_taken)
    visited = set()

    while queue:
        cost, node, path = heapq.heappop(queue)
        if node in visited:
            continue

        visited.add(node)
        path = path + [node]

        if node == end:
            return cost, path

        for neighbor, congestion in network[node].items():
            if neighbor not in visited:
                heapq.heappush(queue, (cost + congestion, neighbor, path))

    return float('inf'), []

# Run the simulation
cost, path = find_best_path('A', 'D')
print(f"Least congested path from A to D: {' -> '.join(path)} with cost: {cost}")
