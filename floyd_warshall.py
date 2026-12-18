inf = float("inf")
graph = [
    [0, 4, 5, inf],
    [inf, 0, -2, inf],
    [inf, inf, 0, 3],
    [inf, inf, inf, 0]
]


def floyd_warshall(graph):
    distances = [row.copy() for row in graph]
    size = len(graph)

    for middle in range(size):
        for start in range(size):
            for finish in range(size):
                through_middle = distances[start][middle] + distances[middle][finish]
                if through_middle < distances[start][finish]:
                    distances[start][finish] = through_middle

    for vertex in range(size):
        if distances[vertex][vertex] < 0:
            raise ValueError("The graph contains a negative cycle")

    return distances


print("Shortest distances:")
for row in floyd_warshall(graph):
    print(row)
