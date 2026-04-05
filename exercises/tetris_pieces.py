# Copyright (c) 2026 cris112212. MIT License — see LICENSE.
"""Tetris Piece Detection — connected components on a 2-D grid.

Given a game board represented as a character grid (``#`` = filled cell),
identify distinct Tetris pieces (connected components using 4-directional
adjacency) and find the largest one.

Algorithm: BFS flood-fill on each unvisited ``#`` cell.

Time  : O(rows * cols)
Space : O(rows * cols)
"""

from collections import deque


def find_pieces(board):
    """Identify all connected components of ``#`` cells.

    Parameters
    ----------
    board : list[str]
        Grid rows — ``'#'`` marks a filled cell, anything else is empty.

    Returns
    -------
    list[list[tuple[int, int]]]
        Each inner list contains the ``(row, col)`` coordinates of one piece.
    """
    if not board:
        return []

    rows, cols = len(board), len(board[0])
    visited = [[False] * cols for _ in range(rows)]
    pieces = []

    for r in range(rows):
        for c in range(cols):
            if board[r][c] == "#" and not visited[r][c]:
                piece = _bfs_flood(board, visited, r, c, rows, cols)
                pieces.append(piece)

    return pieces


def _bfs_flood(board, visited, start_r, start_c, rows, cols):
    """BFS flood-fill from a starting cell; return all connected coordinates."""
    queue = deque([(start_r, start_c)])
    visited[start_r][start_c] = True
    cells = []

    while queue:
        r, c = queue.popleft()
        cells.append((r, c))
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and not visited[nr][nc] and board[nr][nc] == "#":
                visited[nr][nc] = True
                queue.append((nr, nc))

    return cells


# --------------------------------------------------------------------------- #
#  Demo
# --------------------------------------------------------------------------- #

if __name__ == "__main__":
    sample_board = [
        "..##..#.",
        "..##..#.",
        "......#.",
        "##...##.",
        ".#......",
        ".#..##..",
        "....##..",
    ]

    print("Board:")
    for row in sample_board:
        print(f"  {row}")

    pieces = find_pieces(sample_board)
    print(f"\nPieces found  : {len(pieces)}")
    largest = max(pieces, key=len)
    print(f"Largest piece : {len(largest)} cells at {largest}")