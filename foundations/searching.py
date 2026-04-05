# Copyright (c) 2026 cris112212. MIT License — see LICENSE.
"""Binary Search — efficient lookup in sorted sequences.

Time complexity : O(log n)
Space complexity: O(1) iterative / O(log n) recursive
"""


def binary_search(arr, target):
    """Find the index of *target* in a sorted list.

    Parameters
    ----------
    arr : list
        Sorted list of comparable elements.
    target : comparable
        Value to locate.

    Returns
    -------
    int or None
        Index of *target*, or ``None`` if not found.
    """
    left, right = 0, len(arr) - 1

    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return None


def binary_search_range(arr, target_length, key=len):
    """Find the contiguous range of elements whose *key* equals *target_length*.

    Useful when the list is sorted by a secondary attribute (e.g. word length).

    Parameters
    ----------
    arr : list
        Sorted list.
    target_length : int
        Value that ``key(element)`` should match.
    key : callable
        Function applied to each element (default: ``len``).

    Returns
    -------
    tuple[int, int] or None
        ``(start, end)`` indices (inclusive), or ``None`` if no match.
    """
    left, right = 0, len(arr) - 1

    while left <= right:
        mid = (left + right) // 2
        mid_len = key(arr[mid])
        if mid_len == target_length:
            start = end = mid
            while start > 0 and key(arr[start - 1]) == target_length:
                start -= 1
            while end < len(arr) - 1 and key(arr[end + 1]) == target_length:
                end += 1
            return start, end
        elif mid_len > target_length:
            right = mid - 1
        else:
            left = mid + 1

    return None


if __name__ == "__main__":
    data = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    print(f"Array  : {data}")
    print(f"Find 23: index {binary_search(data, 23)}")
    print(f"Find 99: index {binary_search(data, 99)}")