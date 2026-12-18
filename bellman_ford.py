vertices = ["A", "B", "C", "D"]
edges = [
    ("A", "B", 4),
    ("A", "C", 5),
    ("B", "C", -2),
    ("C", "D", 3)
]


def bellman_ford(vertices, edges, start):
    distances = {vertex: float("inf") for vertex in vertices}
    distances[start] = 0

    for _ in range(len(vertices) - 1):
        changed = False
        for source, target, weight in edges:
            new_distance = distances[source] + weight
            if new_distance < distances[target]:
                distances[target] = new_distance
                changed = True

        if not changed:
            break

    for source, target, weight in edges:
        if distances[source] + weight < distances[target]:
            raise ValueError("A negative cycle is reachable from the start")

    return distances


print("Distances from A:", bellman_ford(vertices, edges, "A"))
