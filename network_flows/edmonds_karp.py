# Copyright (c) 2026 cris112212. MIT License — see LICENSE.
"""Edmonds-Karp algorithm — maximum flow via BFS augmenting paths.

The Edmonds-Karp algorithm is a specific implementation of Ford-Fulkerson
that always picks the shortest augmenting path (BFS).  This guarantees
polynomial time complexity.

Time  : O(V * E^2)
Space : O(V^2)  — adjacency/flow matrices
"""

from collections import deque


class FlowNetwork:
    """Directed flow network with integer capacities.

    Parameters
    ----------
    n : int
        Number of vertices (labelled ``0 .. n-1``).
    """

    def __init__(self, n):
        self.n = n
        self.capacity = [[0] * n for _ in range(n)]
        self.flow = [[0] * n for _ in range(n)]

    def add_edge(self, u, v, cap):
        """Add a directed edge ``u -> v`` with capacity *cap*."""
        self.capacity[u][v] = cap

    # ------------------------------------------------------------------ #
    #  BFS — find shortest augmenting path
    # ------------------------------------------------------------------ #

    def _bfs(self, source, sink, parent):
        visited = [False] * self.n
        queue = deque([source])
        visited[source] = True

        while queue:
            u = queue.popleft()
            for v in range(self.n):
                residual = self.capacity[u][v] - self.flow[u][v]
                if not visited[v] and residual > 0:
                    visited[v] = True
                    parent[v] = u
                    if v == sink:
                        return True
                    queue.append(v)
        return False

    # ------------------------------------------------------------------ #
    #  Max-flow computation
    # ------------------------------------------------------------------ #

    def max_flow(self, source, sink):
        """Compute the maximum flow from *source* to *sink*.

        Returns
        -------
        int
            Value of the maximum flow.
        """
        total = 0

        while True:
            parent = [-1] * self.n
            if not self._bfs(source, sink, parent):
                break

            # Find bottleneck along the augmenting path
            bottleneck = float("inf")
            v = sink
            while v != source:
                u = parent[v]
                bottleneck = min(bottleneck, self.capacity[u][v] - self.flow[u][v])
                v = u

            # Update flow along the path (and reverse edges)
            v = sink
            while v != source:
                u = parent[v]
                self.flow[u][v] += bottleneck
                self.flow[v][u] -= bottleneck
                v = u

            total += bottleneck

        return total

    def get_flow_matrix(self):
        """Return a copy of the current flow matrix."""
        return [row[:] for row in self.flow]


# --------------------------------------------------------------------------- #
#  Demo
# --------------------------------------------------------------------------- #

if __name__ == "__main__":
    # 15-node layered network
    g = FlowNetwork(15)

    # Layer 0 -> Layer 1
    for u, v, c in [
        (0, 1, 20), (0, 2, 8), (0, 3, 15), (0, 4, 18),
    ]:
        g.add_edge(u, v, c)

    # Layer 1 -> Layer 2
    for u, v, c in [
        (1, 2, 6), (1, 5, 16), (1, 6, 18), (1, 7, 12),
        (2, 6, 14), (2, 8, 10),
        (3, 6, 15), (3, 8, 21),
        (4, 3, 11), (4, 8, 22), (4, 9, 16),
    ]:
        g.add_edge(u, v, c)

    # Layer 2 -> Layer 3
    for u, v, c in [
        (5, 10, 12),
        (6, 7, 7), (6, 10, 18), (6, 11, 14), (6, 12, 24),
        (7, 10, 9), (7, 13, 20),
        (8, 12, 11),
        (9, 12, 18),
    ]:
        g.add_edge(u, v, c)

    # Layer 3 -> Sink
    for u, v, c in [
        (10, 14, 10), (11, 10, 4), (11, 12, 12), (11, 14, 20),
        (12, 14, 19), (13, 14, 12),
    ]:
        g.add_edge(u, v, c)

    result = g.max_flow(source=0, sink=14)
    print(f"Maximum flow: {result}")

    print("\nFlow matrix:")
    for i, row in enumerate(g.get_flow_matrix()):
        nonzero = {j: f for j, f in enumerate(row) if f > 0}
        if nonzero:
            print(f"  {i}: {nonzero}")