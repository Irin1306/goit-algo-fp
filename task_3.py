import heapq 


def dijkstra(graph, start):
    dist = {node: float('inf') for node in graph}
    parent = {node: None for node in graph}

    dist[start] = 0
    heap = [(0, start)]  

    while heap:
        current_dist, u = heapq.heappop(heap)
 
        if current_dist > dist[u]:
            continue

        for v, weight in graph[u]:
            new_dist = dist[u] + weight

            if new_dist < dist[v]:
                dist[v] = new_dist
                parent[v] = u
                heapq.heappush(heap, (new_dist, v))

    return dist, parent   


def get_path(parent, target):
    path = []
    while target is not None:
        path.append(target)
        target = parent[target]
    return path[::-1]


# Тестування алгоритму Дейкстри
graph = {
    'A': [('B', 6), ('C', 14)],
    'B': [('A', 5), ('D', 3)],
    'C': [('A', 10), ('D', 7)],
    'D': [('B', 3), ('C', 2), ('E', 4)],
    'E': [('D', 4)]
}  

dist, parent = dijkstra(graph, 'A')

print("Найкоротші відстані:")
for node in dist:
    print(node, ":", dist[node])   

print("Шлях A → E:", get_path(parent, 'E'))