# Copyright (c) 2026 cris112212. MIT License — see LICENSE.
"""Merge Sort — divide-and-conquer sorting algorithm.

Time complexity : O(n log n) — all cases
Space complexity: O(n) — auxiliary arrays during merge
Stable          : Yes
"""


def merge_sort(arr):
    """Sort a list using the merge sort algorithm.

    Parameters
    ----------
    arr : list
        List of comparable elements.

    Returns
    -------
    list
        Sorted copy of the input list.
    """
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return _merge(left, right)


def _merge(left, right):
    """Merge two sorted lists into a single sorted list."""
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


if __name__ == "__main__":
    data = [38, 27, 43, 3, 9, 82, 10]
    print(f"Original : {data}")
    print(f"Sorted   : {merge_sort(data)}")