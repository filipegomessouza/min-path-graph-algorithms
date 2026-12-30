from typing import List, Tuple, Set
import heapq

AdjacencyMatrix = List[List[int|float|None]]
AdjacencyList = List[List[Tuple[int, int|float]]]

INF = 10**9

def read_instance(file_path: str) -> AdjacencyMatrix:
    graph: AdjacencyMatrix = []

    with open(file_path, 'r') as file:
        for line in file:
            weights = [int(weight) if weight != '-' else None for weight in line.split()]
            graph.append(weights)

    return graph

def to_adjacency_list(graph: AdjacencyMatrix) -> AdjacencyList:
    adjacency_list: AdjacencyList = [[] for _ in range(len(graph))]

    for i, row in enumerate(graph):
        for j, weight in enumerate(row):
            if weight is not None:
                adjacency_list[i].append((j, weight))

    return adjacency_list

def floyd_warshall(graph: AdjacencyMatrix) -> AdjacencyMatrix:
    num_vertices = len(graph)
    distances: AdjacencyMatrix = [[INF] * num_vertices for _ in range(num_vertices)]

    for i in range(num_vertices):
        for j in range(num_vertices):
            if i == j:
                distances[i][j] = 0
            elif graph[i][j] is not None:
                distances[i][j] = graph[i][j]

    for k in range(num_vertices):
        for i in range(num_vertices):
            for j in range(num_vertices):
                if distances[i][k] < INF and distances[k][j] < INF and distances[i][j] > distances[i][k] + distances[k][j]:
                    distances[i][j] = distances[i][k] + distances[k][j]

    has_negative_cycle = False

    for i in range(num_vertices):
        if distances[i][i] < 0:
            has_negative_cycle = True
            break

    return distances, has_negative_cycle

def dijkstra(graph: AdjacencyList, start_vertex: int) -> List[int|float]:
    num_vertices = len(graph)
    distances: List[int|float] = [INF] * num_vertices
    distances[start_vertex] = 0

    priority_queue: List[Tuple[int|float, int]] = []
    heapq.heappush(priority_queue, (0, start_vertex))

    visited: Set[int] = set()

    while priority_queue:
        min_distance, current_vertex = heapq.heappop(priority_queue)

        if min_distance > distances[current_vertex]:
            continue

        visited.add(current_vertex) 

        for neighbor, weight in graph[current_vertex]:
            if neighbor in visited:
                continue

            distance = min_distance + weight

            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(priority_queue, (distance, neighbor))

    return distances

def bellman_ford(graph: AdjacencyList, start_vertex: int) -> List[int|float]:
    num_vertices = len(graph)
    distances: List[int|float] = [INF] * num_vertices
    distances[start_vertex] = 0

    for _ in range(num_vertices - 1):
        for vertex in range(num_vertices):
            for neighbor, weight in graph[vertex]:
                if distances[vertex] != INF and distances[vertex] + weight < distances[neighbor]:
                    distances[neighbor] = distances[vertex] + weight

    has_negative_cycle = False

    for vertex in range(num_vertices):
        for neighbor, weight in graph[vertex]:
            if distances[vertex] != INF and distances[vertex] + weight < distances[neighbor]:
                has_negative_cycle = True
                break

        if has_negative_cycle:
            break

    return distances, has_negative_cycle

def print_line() -> None:
    print("_" * 50)

def print_negative_cycle_warning(has_negative_cycle: bool) -> None:
    print(f"\nThe graph {'contains' if has_negative_cycle else 'does not contain'} a negative cycle.")

def print_distances(distances: List[int|float]) -> None:
    def to_string(value: int|float) -> str:
        string_value = ''

        if value == INF:
            string_value = '+∞'
        elif value < 0:
            string_value = str(value)
        else:
            string_value = f"+{value}"

        return string_value.rjust(5)


    print(" ".join([to_string(distances[vertex]) for vertex in range(len(distances))]))

INSTANCE_FILE_PATHS: List[str] = [
    'positive_weights_6v_8e.txt',
    'positive_weights_7v_9e.txt',
    'negative_weights_6v_6e.txt',
    'negative_weights_7v_9e.txt',
    'negative_cycle_6v_5e.txt',
    'negative_cycle_7v_7e.txt',
]

for instance_file_path in INSTANCE_FILE_PATHS:
    print(f"Processing instance: {instance_file_path}")

    adjacency_matrix_graph = read_instance(instance_file_path)
    adjacency_list = to_adjacency_list(adjacency_matrix_graph)

    print_line()
    print("\nRunning Floyd-Warshall Algorithm:\n")
    floyd_warshall_distances, floyd_warshall_has_negative_cycle = floyd_warshall(adjacency_matrix_graph)

    for row in floyd_warshall_distances:
        print_distances(row)
    print_negative_cycle_warning(floyd_warshall_has_negative_cycle)

    print_line()
    print(f"\nRunning Dijkstra Algorithm (from all sources):\n")

    for start_vertex in range(len(adjacency_list)):
        dijkstra_distances = dijkstra(adjacency_list, start_vertex)
        print_distances(dijkstra_distances)

    print_line()
    print(f"\nRunning Bellman-Ford Algorithm (from all sources):\n")

    bellman_ford_has_negative_cycle = False

    for start_vertex in range(len(adjacency_list)):
        bellman_ford_distances, has_negative_cycle = bellman_ford(adjacency_list, start_vertex)
        bellman_ford_has_negative_cycle = bellman_ford_has_negative_cycle or has_negative_cycle
        print_distances(bellman_ford_distances)

    print_negative_cycle_warning(bellman_ford_has_negative_cycle)

    print_line()
    print()
