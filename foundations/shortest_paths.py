# Copyright (c) 2026 cris112212. MIT License — see LICENSE.
"""Shortest-path algorithms — Dijkstra, Bellman-Ford, Floyd-Warshall.

Each algorithm works on weighted directed graphs stored as adjacency lists
where ``graph[u]`` is a list of ``(neighbour, weight)`` tuples.
"""

from collections import defaultdict


# --------------------------------------------------------------------------- #
#  Dijkstra's Algorithm
# --------------------------------------------------------------------------- #

def dijkstra(n, graph, source):
    """Single-source shortest paths for non-negative edge weights.

    Time  : O(V^2) with list scan (O((V+E) log V) with a binary heap)
    Space : O(V)

    Parameters
    ----------
    n : int
        Number of vertices.
    graph : dict[int, list[tuple[int, float]]]
        Adjacency list — ``graph[u]`` contains ``(v, weight)`` pairs.
    source : int
        Starting vertex.

    Returns
    -------
    dist : list[float]
        ``dist[v]`` is the shortest distance from *source* to *v*.
    parent : list[int]
        Predecessor array for path reconstruction.
    """
    dist = [float("inf")] * n
    visited = [False] * n
    parent = [-1] * n
    dist[source] = 0
    parent[source] = source

    # Simple O(V^2) implementation (no external heap)
    queue = [[dist[v], v] for v in range(n)]

    while queue:
        queue.sort()
        d, u = queue.pop(0)
        if visited[u]:
            continue
        visited[u] = True

        for v, w in graph[u]:
            if not visited[v] and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                parent[v] = u
                # Update priority in queue
                for item in queue:
                    if item[1] == v:
                        item[0] = dist[v]
                        break

    return dist, parent


# --------------------------------------------------------------------------- #
#  Bellman-Ford Algorithm
# --------------------------------------------------------------------------- #

def bellman_ford(n, graph, source):
    """Single-source shortest paths allowing negative edge weights.

    Detects negative-weight cycles reachable from *source*.

    Time  : O(V * E)
    Space : O(V)

    Parameters
    ----------
    n : int
        Number of vertices.
    graph : dict[int, list[tuple[int, float]]]
        Adjacency list.
    source : int
        Starting vertex.

    Returns
    -------
    dist : list[float]
        Shortest distances (``inf`` if unreachable).
    parent : list[int]
        Predecessor array.

    Raises
    ------
    ValueError
        If a negative-weight cycle is detected.
    """
    dist = [float("inf")] * n
    parent = [-1] * n
    dist[source] = 0
    parent[source] = source

    # Relax all edges V-1 times
    for _ in range(n - 1):
        for u in graph:
            for v, w in graph[u]:
                if dist[u] != float("inf") and dist[u] + w < dist[v]:
                    dist[v] = dist[u] + w
                    parent[v] = u

    # Check for negative-weight cycles
    for u in graph:
        for v, w in graph[u]:
            if dist[u] != float("inf") and dist[u] + w < dist[v]:
                raise ValueError("Graph contains a negative-weight cycle")

    return dist, parent


# --------------------------------------------------------------------------- #
#  Floyd-Warshall Algorithm
# --------------------------------------------------------------------------- #

def floyd_warshall(n, graph):
    """All-pairs shortest paths.

    Time  : O(V^3)
    Space : O(V^2)

    Parameters
    ----------
    n : int
        Number of vertices.
    graph : dict[int, list[tuple[int, float]]]
        Adjacency list.

    Returns
    -------
    list[list[float]]
        Distance matrix where ``dist[i][j]`` is the shortest distance
        from vertex *i* to vertex *j*.
    """
    dist = [[float("inf")] * n for _ in range(n)]

    for i in range(n):
        dist[i][i] = 0

    for u in graph:
        for v, w in graph[u]:
            dist[u][v] = w

    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]

    return dist


# --------------------------------------------------------------------------- #
#  Helper — reconstruct path from parent array
# --------------------------------------------------------------------------- #

def reconstruct_path(parent, source, target):
    """Trace back through the *parent* array to recover the shortest path."""
    if parent[target] == -1:
        return []
    path = []
    v = target
    while v != source:
        path.append(v)
        v = parent[v]
    path.append(source)
    return path[::-1]


# --------------------------------------------------------------------------- #
#  Demo
# --------------------------------------------------------------------------- #

if __name__ == "__main__":
    # Build a sample weighted directed graph
    g = defaultdict(list)
    edges = [
        (0, 1, 4), (0, 7, 8), (1, 2, 8), (1, 7, 11),
        (2, 3, 7), (2, 5, 4), (2, 8, 2), (3, 4, 9),
        (3, 5, 14), (5, 6, 2), (6, 7, 1), (6, 8, 6),
        (7, 8, 7),
    ]
    for u, v, w in edges:
        g[u].append((v, w))

    n = 9
    source = 0

    # Dijkstra
    dist_d, parent_d = dijkstra(n, g, source)
    print("Dijkstra distances :", dist_d)
    print("Dijkstra path 0->4 :", reconstruct_path(parent_d, 0, 4))

    # Bellman-Ford
    dist_bf, parent_bf = bellman_ford(n, g, source)
    print("\nBellman-Ford distances:", dist_bf)

    # Floyd-Warshall (small graph)
    g2 = defaultdict(list)
    for u, v, w in [(0, 1, 1), (0, 2, 3), (0, 3, 4), (1, 0, 1), (1, 2, 1), (2, 1, 1), (2, 3, 1)]:
        g2[u].append((v, w))
    fw = floyd_warshall(4, g2)
    print("\nFloyd-Warshall distance matrix:")
    for row in fw:
        print(row)