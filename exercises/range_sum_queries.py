# Copyright (c) 2026 cris112212. MIT License — see LICENSE.
"""Range Sum Queries — naive vs. prefix-sum optimisation.

Demonstrates how a simple preprocessing step (prefix sums) reduces
per-query time from O(n) to O(1).
"""


def range_sum_naive(arr, left, right):
    """Sum elements ``arr[left..right]`` by iterating.  O(n) per query."""
    return sum(arr[left : right + 1])


def build_prefix_sums(arr):
    """Build a prefix-sum array in O(n).

    ``prefix[i]`` = sum of ``arr[0..i-1]``.
    """
    prefix = [0] * (len(arr) + 1)
    for i in range(len(arr)):
        prefix[i + 1] = prefix[i] + arr[i]
    return prefix


def range_sum_fast(prefix, left, right):
    """Answer a range-sum query in O(1) using the prefix array."""
    return prefix[right + 1] - prefix[left]


# --------------------------------------------------------------------------- #
#  Demo
# --------------------------------------------------------------------------- #

if __name__ == "__main__":
    data = [3, 7, 2, 5, 1, 8, 4, 6]
    prefix = build_prefix_sums(data)

    queries = [(1, 4), (0, 7), (3, 5)]
    print(f"Array: {data}\n")
    for l, r in queries:
        naive = range_sum_naive(data, l, r)
        fast = range_sum_fast(prefix, l, r)
        print(f"  sum[{l}..{r}] = {naive}  (naive)  {fast}  (prefix)")