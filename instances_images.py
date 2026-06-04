from typing import List
import graphviz

AdjacencyMatrix = List[List[int|float|None]]

def read_instance(file_path: str) -> AdjacencyMatrix:
    graph: AdjacencyMatrix = []

    with open(file_path, 'r') as file:
        for line in file:
            weights = [int(weight) if weight != '-' else None for weight in line.split()]
            graph.append(weights)

    return graph

INSTANCE_FILE_PATHS: List[str] = [
    'positive_weights_6v_6e.txt',
    'positive_weights_7v_8e.txt',
    'negative_weights_6v_6e.txt',
    'negative_weights_7v_8e.txt',
    'negative_cycle_6v_5e.txt',
    'negative_cycle_7v_7e.txt',
]

for instance_file_path in INSTANCE_FILE_PATHS:
    adjacency_matrix_graph = read_instance(instance_file_path)
    
    graphviz_graph = graphviz.Graph(format='png')
    graphviz_graph.attr(rankdir='LR')

    graphviz_graph.attr('node',
        shape='circle',
        fixedsize='true',
        width='0.4',
        style='filled',
        fillcolor='lightblue',
        penwidth='2.5',
    )

    graphviz_graph.attr('edge', penwidth='2.5')

    for vertex, neighbors in enumerate(adjacency_matrix_graph):
        graphviz_graph.node(str(vertex))
   
    for i, neighbors in enumerate(adjacency_matrix_graph):
        for j, weight in enumerate(neighbors):
            if j < i:
                continue

            if weight is not None:
                graphviz_graph.edge(str(i), str(j), label=str(weight))

    output_file_path = f"instances_images/{instance_file_path.replace('.txt', '')}"
    graphviz_graph.render(output_file_path, cleanup=True)
