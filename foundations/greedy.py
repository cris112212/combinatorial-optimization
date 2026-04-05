# Copyright (c) 2026 cris112212. MIT License — see LICENSE.
"""Greedy algorithms — fractional knapsack.

Greedy strategies make locally optimal choices at each step.  The fractional
knapsack admits a greedy solution because items can be split.
"""

from foundations.sorting import merge_sort


# --------------------------------------------------------------------------- #
#  Fractional Knapsack
# --------------------------------------------------------------------------- #

def fractional_knapsack(weights, values, capacity):
    """Solve the fractional knapsack problem via a greedy strategy.

    Items are sorted by value-to-weight ratio in descending order.
    Whole items are taken first; the last item may be taken partially.

    Time  : O(n log n) — dominated by sorting
    Space : O(n)

    Parameters
    ----------
    weights : list[float]
        Weight of each item.
    values : list[float]
        Value of each item.
    capacity : float
        Maximum weight the knapsack can hold.

    Returns
    -------
    tuple[float, list[tuple[int, float]]]
        ``(total_value, selections)`` where each selection is
        ``(item_index, fraction_taken)``.
    """
    n = len(weights)
    items = sorted(range(n), key=lambda i: values[i] / weights[i], reverse=True)

    total_value = 0.0
    selections = []
    remaining = capacity

    for i in items:
        if remaining <= 0:
            break
        if weights[i] <= remaining:
            total_value += values[i]
            remaining -= weights[i]
            selections.append((i, 1.0))
        else:
            fraction = remaining / weights[i]
            total_value += values[i] * fraction
            remaining = 0
            selections.append((i, round(fraction, 4)))

    return total_value, selections


# --------------------------------------------------------------------------- #
#  Demo
# --------------------------------------------------------------------------- #

if __name__ == "__main__":
    weights = [10, 20, 30, 40, 50]
    values = [20, 30, 66, 40, 60]
    cap = 100

    total, selections = fractional_knapsack(weights, values, cap)
    print(f"Weights  : {weights}")
    print(f"Values   : {values}")
    print(f"Capacity : {cap}")
    print(f"Total    : {total}")
    print(f"Items    : {selections}")