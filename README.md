# Minimum Path Graph Algorithms

Python implementations of three classic shortest path algorithms (**Dijkstra**, **Bellman-Ford** and **Floyd-Warshall**) run on a set of small directed, weighted graph instances. The instances cover graphs with positive weights, graphs with negative weights and graphs with negative cycles, so you can see where each algorithm works and where it breaks.

## Shortest path problems

Let $G = (V, E)$ be a directed graph where each edge $(u, v)$ has a weight $w(u, v)$. The weight of a path is the sum of the weights of its edges. The **shortest path distance** $\delta(u, v)$ is the smallest weight of any path from $u$ to $v$, or $+\infty$ when $v$ cannot be reached from $u$.

There are two variants of the problem:

- **Single-source shortest paths (SSSP):** given a source vertex $s$, find $\delta(s, v)$ for every vertex $v$.
- **All-pairs shortest paths (APSP):** find $\delta(u, v)$ for every pair of vertices $(u, v)$. One way to solve it is to run an SSSP algorithm once from each vertex. Another is to use an algorithm built for APSP.

### Negative weights and negative cycles

Edges can have negative weights. That is fine as long as there is no **negative cycle**, meaning a cycle whose total weight is below zero. If a path from $u$ to $v$ can pass through a negative cycle, going around the cycle again always makes the path cheaper. In that case $\delta(u, v)$ is not well defined ($-\infty$). A correct algorithm should **report the negative cycle** instead of returning distances.

## Algorithms

All three algorithms are in [`main.py`](main.py).

- **Dijkstra (SSSP):** a greedy algorithm. It always settles the unvisited vertex with the smallest known distance next, using a binary heap (`heapq`). A settled vertex is never updated again. This is correct for non-negative weights. With negative weights the result is **not guaranteed to be correct**, and the algorithm cannot detect negative cycles.
- **Bellman-Ford (SSSP):** relaxes every edge $|V| - 1$ times, then makes one extra pass. If any distance still goes down in that pass, a negative cycle can be reached from the source.
- **Floyd-Warshall (APSP):** dynamic programming over intermediate vertices. It checks, for each vertex $k$, whether a path from $i$ to $j$ gets shorter by going through $k$. The graph has a negative cycle if any vertex ends up with a negative distance to itself (a negative value on the diagonal).

| Algorithm      | Problem | Time complexity         | Negative weights | Detects negative cycles |
| -------------- | ------- | ----------------------- | :--------------: | :---------------------: |
| Dijkstra       | SSSP    | $O((V + E) \log V)$     | ❌               | ❌                      |
| Bellman-Ford   | SSSP    | $O(V \cdot E)$          | ✅               | ✅                      |
| Floyd-Warshall | APSP    | $O(V^3)$                | ✅               | ✅                      |

`main.py` runs Dijkstra and Bellman-Ford **once from each vertex**, so they also produce all-pairs results that can be compared with Floyd-Warshall row by row. That multiplies their cost by $V$.

## Instances

### File format

Each instance is a plain text file holding the **adjacency matrix** of a directed graph:

- A graph with $n$ vertices has $n$ lines with $n$ space-separated entries each. Vertices are numbered $0$ to $n - 1$.
- The entry in row $i$, column $j$ is the integer weight of the edge $i \to j$.
- `-` means there is no edge from $i$ to $j$.

File names follow the pattern `<category>_<V>v_<E>e.txt`, where `V` is the number of vertices and `E` the number of edges. For example, `positive_weights_6v_8e.txt`:

```text
- 4 2 - - -
- - - 5 1 -
- 3 - - 7 -
- - - - 2 -
- - - 6 - -
- - - - - -
```

In every instance the vertex with the highest number has no edges at all, so the distances to and from it are $+\infty$.

### Positive weights

All edge weights are positive. All three algorithms return the same distances.

| [`positive_weights_6v_8e.txt`](positive_weights_6v_8e.txt) | [`positive_weights_7v_9e.txt`](positive_weights_7v_9e.txt) |
| :---: | :---: |
| ![positive_weights_6v_8e](instances_images/positive_weights_6v_8e.png) | ![positive_weights_7v_9e](instances_images/positive_weights_7v_9e.png) |

### Negative weights (no negative cycle)

Some edges have negative weights, but there is no negative cycle. Bellman-Ford and Floyd-Warshall return correct distances.

| [`negative_weights_6v_6e.txt`](negative_weights_6v_6e.txt) | [`negative_weights_7v_9e.txt`](negative_weights_7v_9e.txt) |
| :---: | :---: |
| ![negative_weights_6v_6e](instances_images/negative_weights_6v_6e.png) | ![negative_weights_7v_9e](instances_images/negative_weights_7v_9e.png) |

- **`negative_weights_6v_6e`** shows **Dijkstra giving a wrong result**. Starting from vertex `1`, Dijkstra settles vertex `4` with distance `-1` (direct edge `1 → 4`). It does this before it explores the path `1 → 3 → 4`, which weighs `3 + (-5) = -2`. Since vertex `4` is already settled, Dijkstra never corrects it. Bellman-Ford and Floyd-Warshall both find `-2`.
- **`negative_weights_7v_9e`**: here Dijkstra happens to return the correct distances. Negative weights do not always break Dijkstra, but its result is no longer guaranteed to be correct.

### Negative cycles

Each graph has at least one negative cycle. Bellman-Ford and Floyd-Warshall report it. The distances they print for vertices affected by the cycle have no meaning. Dijkstra still returns numbers and never notices the cycle.

| [`negative_cycle_6v_5e.txt`](negative_cycle_6v_5e.txt) | [`negative_cycle_7v_7e.txt`](negative_cycle_7v_7e.txt) |
| :---: | :---: |
| ![negative_cycle_6v_5e](instances_images/negative_cycle_6v_5e.png) | ![negative_cycle_7v_7e](instances_images/negative_cycle_7v_7e.png) |

- **`negative_cycle_6v_5e`**: cycle `1 → 2 → 3 → 1`, weight `-4 + 2 + 1 = -1`.
- **`negative_cycle_7v_7e`**: cycles `2 → 3 → 4 → 2` (weight `1 + 3 - 7 = -3`) and `2 → 3 → 5 → 4 → 2` (weight `1 + 2 + 3 - 7 = -1`).

## Project structure

```text
.
├── main.py                 # Algorithms and the script that runs them on every instance
├── instances_images.py     # Draws each instance as a PNG with Graphviz
├── instances_images/       # Generated instance images
├── *.txt                   # Graph instances (adjacency matrices)
└── requirements.txt        # Python dependencies (only needed for instances_images.py)
```

## How to run

### Requirements

- **Python 3.10+** (the code uses the `int | float` type union syntax).
- To generate the images only: the [Graphviz](https://graphviz.org/download/) system package (it provides the `dot` command) and the `graphviz` Python package from `requirements.txt`.

Run both scripts from the repository root, because the instance paths are relative.

### Running the algorithms

`main.py` uses only the Python standard library:

```bash
python3 main.py
```

For each instance, the script prints:

1. The Floyd-Warshall distance matrix and whether a negative cycle was found.
2. The Dijkstra distances from each source vertex, one row per source.
3. The Bellman-Ford distances from each source vertex, one row per source, and whether a negative cycle was found.

In every matrix, the value in row `i`, column `j` is the distance from `i` to `j`. `+∞` means `j` cannot be reached from `i`.

### Generating the instance images

Install Graphviz with your system's package manager, for example on Debian/Ubuntu:

```bash
sudo apt install graphviz
```

Then create a virtual environment, install the Python dependency and run the script:

```bash
python3 -m venv venv
```

```bash
source venv/bin/activate
```

```bash
pip install -r requirements.txt
```

```bash
python instances_images.py
```

The images are written to `instances_images/`.

### Adding a new instance

1. Create a `.txt` file in the format described in [File format](#file-format).
2. Add its file name to the `INSTANCE_FILE_PATHS` list in **both** `main.py` and `instances_images.py`.
