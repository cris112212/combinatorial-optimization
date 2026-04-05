# Copyright (c) 2026 cris112212. MIT License — see LICENSE.
"""Word Ladder Solver — find the shortest transformation between two words.

Given a dictionary and pairs of words, find the shortest sequence of
single-letter substitutions that transforms one word into the other.
Every intermediate word must exist in the dictionary.

Algorithm pipeline:
    1. Merge-sort the dictionary by word length (then alphabetically).
    2. Binary-search to extract words of the required length.
    3. Build an adjacency graph (Hamming distance == 1).
    4. BFS for the shortest transformation path.

Example::

    cat -> cot -> cog -> dog   (distance 3)
"""

import os
import time
from collections import deque


# --------------------------------------------------------------------------- #
#  Sorting & searching helpers
# --------------------------------------------------------------------------- #

def _merge_sort(words):
    """Sort words by length first, then lexicographically."""
    if len(words) <= 1:
        return words
    mid = len(words) // 2
    return _merge(_merge_sort(words[:mid]), _merge_sort(words[mid:]))


def _merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if (len(left[i]), left[i]) <= (len(right[j]), right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def _binary_search_length(words, length):
    """Return ``(start, end)`` indices for words of the given *length*."""
    lo, hi = 0, len(words) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if len(words[mid]) == length:
            start = end = mid
            while start > 0 and len(words[start - 1]) == length:
                start -= 1
            while end < len(words) - 1 and len(words[end + 1]) == length:
                end += 1
            return start, end
        elif len(words[mid]) > length:
            hi = mid - 1
        else:
            lo = mid + 1
    return None


# --------------------------------------------------------------------------- #
#  Graph construction
# --------------------------------------------------------------------------- #

def _hamming_one(w1, w2):
    """Return ``True`` if two equal-length words differ by exactly one letter."""
    diff = 0
    for a, b in zip(w1, w2):
        if a != b:
            diff += 1
            if diff > 1:
                return False
    return diff == 1


def _build_adjacency(words):
    """Build adjacency list for words connected by Hamming distance 1."""
    n = len(words)
    adj = [[] for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            if _hamming_one(words[i], words[j]):
                adj[i].append(j)
                adj[j].append(i)
    return adj


# --------------------------------------------------------------------------- #
#  BFS shortest path
# --------------------------------------------------------------------------- #

def _bfs_path(adj, source, target):
    """Return the shortest path from *source* to *target* using BFS."""
    n = len(adj)
    visited = [False] * n
    path = [[] for _ in range(n)]
    queue = deque([source])
    visited[source] = True
    path[source] = [source]

    while queue:
        u = queue.popleft()
        for v in adj[u]:
            if not visited[v]:
                visited[v] = True
                path[v] = path[u] + [v]
                if v == target:
                    return path[v]
                queue.append(v)
    return []


# --------------------------------------------------------------------------- #
#  Public API
# --------------------------------------------------------------------------- #

def solve(dictionary_path, queries):
    """Solve a batch of word-ladder queries.

    Parameters
    ----------
    dictionary_path : str
        Path to a text file with one word per line.
    queries : list[tuple[str, str]]
        Each element is ``(start_word, end_word)``.

    Returns
    -------
    list[tuple[int, list[str]]]
        For each query: ``(distance, word_path)``.
        Distance is ``-1`` if no path exists.
    """
    with open(dictionary_path) as f:
        raw = f.read().split()

    dictionary = _merge_sort(raw)
    cache = {}
    results = []

    for start, end in queries:
        # Edge cases
        if start not in dictionary or end not in dictionary:
            results.append((-1, [start, end]))
            continue
        if start == end:
            results.append((0, [start]))
            continue
        if _hamming_one(start, end):
            results.append((1, [start, end]))
            continue

        word_len = len(start)
        bounds = _binary_search_length(dictionary, word_len)
        if bounds is None:
            results.append((-1, [start, end]))
            continue

        lo, hi = bounds
        subset = dictionary[lo : hi + 1]

        # Build (or retrieve cached) adjacency graph
        if word_len not in cache:
            cache[word_len] = (subset, _build_adjacency(subset))
        subset, adj = cache[word_len]

        idx_a = subset.index(start) if start in subset else -1
        idx_b = subset.index(end) if end in subset else -1
        if idx_a == -1 or idx_b == -1:
            results.append((-1, [start, end]))
            continue

        path_idx = _bfs_path(adj, idx_a, idx_b)
        if path_idx:
            word_path = [subset[i] for i in path_idx]
            results.append((len(word_path) - 1, word_path))
        else:
            results.append((-1, [start, end]))

    return results


# --------------------------------------------------------------------------- #
#  CLI entry point
# --------------------------------------------------------------------------- #

if __name__ == "__main__":
    data_dir = os.path.join(os.path.dirname(__file__), "data")
    dict_file = os.path.join(data_dir, "sample_dictionary.txt")
    input_file = os.path.join(data_dir, "sample_input.txt")

    if not os.path.isfile(dict_file):
        print(f"Dictionary not found: {dict_file}")
        print("Place a word list (one word per line) in word_ladder/data/sample_dictionary.txt")
        raise SystemExit(1)

    # Read query pairs
    queries = []
    if os.path.isfile(input_file):
        with open(input_file) as f:
            for line in f:
                parts = line.split()
                if len(parts) == 2:
                    queries.append(tuple(parts))
    else:
        # Default demo queries
        queries = [("cat", "dog"), ("hit", "cog"), ("lead", "gold")]

    start = time.time()
    results = solve(dict_file, queries)
    elapsed = time.time() - start

    for (dist, path), (w1, w2) in zip(results, queries):
        print(f"{w1} -> {w2} : distance {dist}")
        if dist > 0:
            print(f"  path: {' -> '.join(path)}")

    print(f"\nElapsed: {elapsed:.3f}s")