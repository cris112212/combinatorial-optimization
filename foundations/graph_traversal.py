# Copyright (c) 2026 cris112212. MIT License — see LICENSE.
"""Graph traversal algorithms — BFS, DFS, connected components, bipartite check.

All functions operate on graphs stored as adjacency lists: ``graph[u]``
returns the neighbours of vertex *u*.
"""

from collections import deque


# --------------------------------------------------------------------------- #
#  Breadth-First Search (BFS)
# --------------------------------------------------------------------------- #

def bfs_shortest_distance(n, graph, source, target):
    """Return the shortest-path distance (number of edges) between two vertices.

    Parameters
    ----------
    n : int
        Number of vertices.
    graph : list[list[int]]
        Adjacency list.
    source, target : int
        Start and end vertices.

    Returns
    -------
    int
        Minimum number of edges, or ``-1`` if unreachable.
    """
    visited = [False] * n
    dist = [float("inf")] * n
    queue = deque([source])
    visited[source] = True
    dist[source] = 0

    while queue:
        u = queue.popleft()
        for v in graph[u]:
            if not visited[v]:
                visited[v] = True
                dist[v] = dist[u] + 1
                if v == target:
                    return dist[v]
                queue.append(v)
    return -1


def bfs_shortest_path(n, graph, source, target):
    """Return the shortest path (list of vertices) between two vertices.

    Parameters
    ----------
    n : int
        Number of vertices.
    graph : list[list[int]]
        Adjacency list.
    source, target : int
        Start and end vertices.

    Returns
    -------
    list[int]
        Vertex sequence from *source* to *target*, or empty list if unreachable.
    """
    visited = [False] * n
    parent = [-1] * n
    queue = deque([source])
    visited[source] = True

    while queue:
        u = queue.popleft()
        for v in graph[u]:
            if not visited[v]:
                visited[v] = True
                parent[v] = u
                if v == target:
                    return _reconstruct(parent, source, target)
                queue.append(v)
    return []


def _reconstruct(parent, source, target):
    path = []
    v = target
    while v != source:
        path.append(v)
        v = parent[v]
    path.append(source)
    return path[::-1]


# --------------------------------------------------------------------------- #
#  Depth-First Search (DFS)
# --------------------------------------------------------------------------- #

def dfs(n, graph, source):
    """Return the list of vertices reachable from *source* (DFS order).

    Parameters
    ----------
    n : int
        Number of vertices.
    graph : list[list[int]]
        Adjacency list.
    source : int
        Starting vertex.

    Returns
    -------
    list[int]
        Vertices visited in DFS order.
    """
    visited = [False] * n
    order = []

    def _visit(u):
        visited[u] = True
        order.append(u)
        for v in graph[u]:
            if not visited[v]:
                _visit(v)

    _visit(source)
    return order


# --------------------------------------------------------------------------- #
#  Connected components
# --------------------------------------------------------------------------- #

def connected_components(n, graph):
    """Return the number of connected components and their vertex sets.

    Parameters
    ----------
    n : int
        Number of vertices.
    graph : list[list[int]]
        Adjacency list (undirected graph).

    Returns
    -------
    list[list[int]]
        Each inner list contains the vertices of one component.
    """
    visited = [False] * n
    components = []

    def _visit(u, component):
        visited[u] = True
        component.append(u)
        for v in graph[u]:
            if not visited[v]:
                _visit(v, component)

    for u in range(n):
        if not visited[u]:
            comp = []
            _visit(u, comp)
            components.append(comp)

    return components


# --------------------------------------------------------------------------- #
#  Bipartite check
# --------------------------------------------------------------------------- #

def is_bipartite(n, graph):
    """Determine whether an undirected graph is bipartite (2-colourable).

    Parameters
    ----------
    n : int
        Number of vertices.
    graph : list[list[int]]
        Adjacency list.

    Returns
    -------
    bool
        ``True`` if the graph is bipartite.
    """
    colour = [-1] * n

    for start in range(n):
        if colour[start] != -1:
            continue
        queue = deque([start])
        colour[start] = 0
        while queue:
            u = queue.popleft()
            for v in graph[u]:
                if colour[v] == -1:
                    colour[v] = 1 - colour[u]
                    queue.append(v)
                elif colour[v] == colour[u]:
                    return False
    return True


# --------------------------------------------------------------------------- #
#  Helper — build undirected adjacency list
# --------------------------------------------------------------------------- #

def build_undirected(n, edges):
    """Create an adjacency list from a list of ``(u, v)`` edges."""
    graph = [[] for _ in range(n)]
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)
    return graph


# --------------------------------------------------------------------------- #
#  Demo
# --------------------------------------------------------------------------- #

if __name__ == "__main__":
    edges = [(0, 1), (0, 2), (1, 3), (3, 4), (2, 4), (6, 7)]
    n = 8
    g = build_undirected(n, edges)

    print("BFS distance 0 -> 4:", bfs_shortest_distance(n, g, 0, 4))
    print("BFS path     0 -> 4:", bfs_shortest_path(n, g, 0, 4))
    print("DFS from 0         :", dfs(n, g, 0))
    print("Connected components:", connected_components(n, g))
    print("Bipartite?          :", is_bipartite(n, g))