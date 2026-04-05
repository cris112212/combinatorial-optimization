# Copyright (c) 2026 cris112212. MIT License — see LICENSE.
"""Minimum-cost maximum-flow — successive shortest paths with Dijkstra.

Finds the maximum flow through a network while minimising total cost.
Uses Dijkstra's algorithm (with a priority queue) to find the cheapest
augmenting path at each iteration.

Time  : O(V * E * log V)  per augmentation
Space : O(V^2)
"""

import copy
import heapq


# --------------------------------------------------------------------------- #
#  Graph transformation utilities
# --------------------------------------------------------------------------- #

def remove_lower_bounds(capacities, demands, lower_bounds):
    """Transform a network with lower bounds into one without.

    For every edge ``(u, v)`` with lower bound ``l``:
      - Reduce capacity by ``l``
      - Adjust demands: ``demand[u] += l``, ``demand[v] -= l``

    Returns
    -------
    tuple
        ``(new_capacities, new_demands, zero_lower_bounds)``
    """
    n = len(capacities)
    cap = copy.deepcopy(capacities)
    dem = copy.deepcopy(demands)
    lb = copy.deepcopy(lower_bounds)

    for i in range(n):
        for j in range(n):
            if lb[i][j] > 0:
                cap[i][j] -= lb[i][j]
                dem[i] += lb[i][j]
                dem[j] -= lb[i][j]
                lb[i][j] = 0

    return cap, dem, lb


def add_super_nodes(capacities, demands):
    """Add super-source (index 0) and super-sink (last index) for demands.

    Nodes with negative demand (supply) get an edge from the super-source.
    Nodes with positive demand (consumption) get an edge to the super-sink.

    Returns
    -------
    list[list[int]]
        Expanded capacity matrix of size ``(n+2) x (n+2)``.
    """
    n = len(capacities)
    size = n + 2
    new_cap = [[0] * size for _ in range(size)]

    # Copy original capacities (shifted by 1)
    for i in range(n):
        for j in range(n):
            new_cap[i + 1][j + 1] = capacities[i][j]

    # Super-source edges (row 0)
    for i in range(n):
        if demands[i] < 0:
            new_cap[0][i + 1] = -demands[i]

    # Super-sink edges (last column)
    for i in range(n):
        if demands[i] > 0:
            new_cap[i + 1][size - 1] = demands[i]

    return new_cap


def matrix_add(a, b):
    """Element-wise addition of two matrices."""
    return [[a[i][j] + b[i][j] for j in range(len(a[0]))] for i in range(len(a))]


# --------------------------------------------------------------------------- #
#  Min-cost max-flow solver
# --------------------------------------------------------------------------- #

def min_cost_max_flow(capacity, cost, source, sink):
    """Compute the minimum-cost maximum flow.

    Parameters
    ----------
    capacity : list[list[int]]
        Capacity matrix.
    cost : list[list[int]]
        Cost-per-unit-flow matrix.
    source, sink : int
        Super-source and super-sink indices.

    Returns
    -------
    tuple[int, int, list[list[int]]]
        ``(total_flow, total_cost, flow_matrix)``
    """
    n = len(capacity)
    flow = [[0] * n for _ in range(n)]
    adj = [[j for j, c in enumerate(row) if c > 0] for row in capacity]

    def _dijkstra():
        dist = [float("inf")] * n
        prev = [None] * n
        visited = [False] * n
        dist[source] = 0
        pq = [(0, source)]

        while pq:
            d, u = heapq.heappop(pq)
            if visited[u]:
                continue
            visited[u] = True
            for v in adj[u]:
                residual = capacity[u][v] - flow[u][v]
                if residual > 0:
                    new_dist = dist[u] + cost[u][v]
                    if new_dist < dist[v]:
                        dist[v] = new_dist
                        prev[v] = u
                        heapq.heappush(pq, (new_dist, v))
        return prev

    total_flow = 0
    total_cost = 0

    while True:
        prev = _dijkstra()
        if prev[sink] is None:
            break

        # Find bottleneck
        bottleneck = float("inf")
        v = sink
        while v != source:
            u = prev[v]
            bottleneck = min(bottleneck, capacity[u][v] - flow[u][v])
            v = u

        # Augment flow
        total_flow += bottleneck
        v = sink
        while v != source:
            u = prev[v]
            flow[u][v] += bottleneck
            flow[v][u] -= bottleneck
            total_cost += bottleneck * cost[u][v]
            v = u

    return total_flow, total_cost, flow


# --------------------------------------------------------------------------- #
#  Demo — network with lower bounds and costs
# --------------------------------------------------------------------------- #

if __name__ == "__main__":
    # 13-node network (nodes 0-12) with lower bounds and per-edge costs
    capacities = [
        [0, 6, 0, 0, 16, 18, 12, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 14, 0, 10, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 15, 0, 21, 0, 0, 0, 0, 0],
        [0, 0, 11, 0, 0, 0, 0, 22, 16, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 12, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 7, 0, 0, 18, 14, 24, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 9, 0, 0, 20],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 10, 11, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 18, 7],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 0, 12, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    ]

    demands = [-20, -8, -15, -18, 0, 0, 0, 0, 0, 10, 20, 19, 12]

    lower_bounds = [
        [0, 1, 0, 0, 2, 2, 2, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 3, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 3, 0, 1, 0, 0, 0, 0, 0],
        [0, 0, 1, 0, 0, 0, 0, 1, 3, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 1, 0, 0, 3, 2, 2, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 2],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    ]

    costs = [
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 1, 0, 0, 2, 2, 2, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 3, 0, 1, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 3, 0, 1, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 1, 0, 0, 0, 0, 1, 3, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 3, 2, 2, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 2, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 1, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    ]

    # Step 1: Remove lower bounds
    cap1, dem1, _ = remove_lower_bounds(capacities, demands, lower_bounds)

    # Step 2: Add super-source and super-sink
    cap2 = add_super_nodes(cap1, dem1)

    # Step 3: Solve
    flow_val, cost_val, flow_matrix = min_cost_max_flow(cap2, costs, 0, 14)

    print(f"Maximum flow : {flow_val}")
    print(f"Minimum cost : {cost_val}")
    print("\nNon-zero flows:")
    for i in range(len(flow_matrix)):
        for j in range(len(flow_matrix)):
            if flow_matrix[i][j] > 0:
                print(f"  {i} -> {j} : {flow_matrix[i][j]}")