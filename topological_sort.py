from collections import deque

graph = {
    "A": ["C"],
    "B": ["C", "D"],
    "C": ["E"],
    "D": ["E"],
    "E": []
}


def topological_sort(graph):
    in_degree = {vertex: 0 for vertex in graph}

    for neighbors in graph.values():
        for neighbor in neighbors:
            in_degree[neighbor] += 1

    queue = deque(vertex for vertex in graph if in_degree[vertex] == 0)
    order = []

    while queue:
        vertex = queue.popleft()
        order.append(vertex)

        for neighbor in graph[vertex]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)

    if len(order) != len(graph):
        raise ValueError("The graph contains a cycle")

    return order


print("Topological order:", topological_sort(graph))
