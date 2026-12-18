from heapq import heappop, heappush

graph = {
    "A": [("B", 6), ("C", 2)],
    "B": [("D", 1)],
    "C": [("B", 2), ("D", 7)],
    "D": []
}


def dijkstra(graph, start):
    distances = {vertex: float("inf") for vertex in graph}
    distances[start] = 0
    queue = [(0, start)]

    while queue:
        distance, vertex = heappop(queue)
        if distance > distances[vertex]:
            continue

        for neighbor, weight in graph[vertex]:
            new_distance = distance + weight
            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                heappush(queue, (new_distance, neighbor))

    return distances


print("Distances from A:", dijkstra(graph, "A"))
