import heapq

def dijkstra(graph, start):
    # Dictionary to store shortest distances
    shortest_distance = {node: float('inf') for node in graph}
    shortest_distance[start] = 0
    predecessor = {}
    pq = [(0, start)]  # priority queue (distance, node)

    while pq:
        (current_distance, current_node) = heapq.heappop(pq)
        for neighbor, weight in graph[current_node].items():
            distance = current_distance + weight
            if distance < shortest_distance[neighbor]:
                shortest_distance[neighbor] = distance
                predecessor[neighbor] = current_node
                heapq.heappush(pq, (distance, neighbor))

    return shortest_distance, predecessor

def shortest_path(predecessor, start, goal):
    path = []
    node = goal
    while node != start:
        path.insert(0, node)
        node = predecessor[node]
    path.insert(0, start)
    return path

# Define the network (Graph)
graph = {
    'A': {'B': 4, 'C': 2},
    'B': {'A': 4, 'C': 1, 'D': 5},
    'C': {'A': 2, 'B': 1, 'D': 8, 'E': 10},
    'D': {'B': 5, 'C': 8, 'E': 2, 'Z': 6},
    'E': {'C': 10, 'D': 2, 'Z': 3},
    'Z': {'D': 6, 'E': 3}
}

# Take source and destination input
start_node = input("Enter Source Node: ").upper()
goal_node = input("Enter Destination Node: ").upper()

distances, predecessor = dijkstra(graph, start_node)

# Display results
print("\n--- Link State Routing Table ---")
for node in distances:
    print(f"Shortest distance from {start_node} to {node}: {distances[node]}")

print("\nShortest Path from", start_node, "to", goal_node, ":",
      " → ".join(shortest_path(predecessor, start_node, goal_node)))
