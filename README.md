# Combinatorial Optimization

Algorithm implementations and optimisation problems from a graduate-level
combinatorial optimisation course. Pure Python, no external dependencies.

## Repository structure

```
combinatorial-optimization/
├── foundations/             Classical algorithms
│   ├── sorting.py               Merge sort              O(n log n)
│   ├── searching.py             Binary search            O(log n)
│   ├── graph_traversal.py       BFS, DFS, components, bipartite check
│   ├── shortest_paths.py        Dijkstra, Bellman-Ford, Floyd-Warshall
│   ├── dynamic_programming.py   Coin change (DP), maximum subarray
│   └── greedy.py                Fractional knapsack
│
├── word_ladder/            Project — shortest word transformations
│   ├── solver.py                Merge sort + binary search + BFS
│   └── data/                    Sample dictionary and queries
│
├── network_flows/          Project — maximum flow & minimum cost
│   ├── edmonds_karp.py          Edmonds-Karp max-flow     O(V·E²)
│   └── min_cost_max_flow.py     Dijkstra MCMF + lower-bound transforms
│
└── exercises/              Short algorithmic challenges
    ├── tetris_pieces.py         Connected components on a grid (BFS)
    ├── range_sum_queries.py     Naive O(n) vs prefix-sum O(1)
    └── circle_square_area.py    Quadtree area approximation
```

## Highlights

### Word Ladder Solver

Given a dictionary and two words of equal length, find the shortest
chain of single-letter substitutions that transforms one into the other
(every intermediate word must be in the dictionary).

```
cat → cot → cog → dog   (distance 3)
```

**Pipeline:** custom merge sort (by word length) → binary search to
extract equal-length words → Hamming-distance adjacency graph → BFS
shortest path.

### Network Flows

**Edmonds-Karp** (BFS-based Ford-Fulkerson) for maximum flow on a
15-node layered network.

**Minimum-cost maximum flow** with:
- Lower-bound removal (transforms constrained networks into standard ones)
- Super-source / super-sink insertion for demand nodes
- Dijkstra-based successive shortest-path augmentation

### Foundations

Self-contained implementations of core algorithms, each with docstrings
explaining time/space complexity and a runnable demo:

| Category | Algorithms |
|----------|-----------|
| Sorting | Merge sort |
| Searching | Binary search, range search |
| Graph traversal | BFS (distance + path), DFS, connected components, bipartite check |
| Shortest paths | Dijkstra, Bellman-Ford, Floyd-Warshall |
| Dynamic programming | Minimum coin change, maximum subarray sum |
| Greedy | Fractional knapsack |

## Tech stack

- **Python 3.8+** — standard library only (`collections`, `heapq`, `math`)
- No external packages required

## How to run

```bash
# Run any module directly
python -m foundations.shortest_paths
python -m word_ladder.solver
python -m network_flows.edmonds_karp
python -m exercises.tetris_pieces

# Or run individual files
python foundations/graph_traversal.py
python network_flows/min_cost_max_flow.py
```

The word-ladder solver expects a dictionary file at
`word_ladder/data/sample_dictionary.txt` (one word per line).
A small sample dictionary is included.