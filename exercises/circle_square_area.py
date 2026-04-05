# Copyright (c) 2026 cris112212. MIT License — see LICENSE.
"""Circle-Square Intersection Area — recursive quadtree approximation.

Computes the area of the intersection between a circle and an
axis-aligned square using a divide-and-conquer (quadtree) approach.

At each level of recursion the square is split into four quadrants.
When a quadrant is small enough, a point-in-circle test decides
whether to count the area.

Time  : O(1/epsilon * log(1/epsilon))  — depends on target precision
"""

import math


def circle_square_area(cx, cy, r, sx, sy, side, min_side=0.01):
    """Approximate the area where a circle and a square overlap.

    Parameters
    ----------
    cx, cy : float
        Circle centre.
    r : float
        Circle radius.
    sx, sy : float
        Bottom-left corner of the square.
    side : float
        Side length of the square.
    min_side : float
        Stop subdividing when the square is smaller than this (controls
        precision vs. speed).

    Returns
    -------
    float
        Approximate intersection area.
    """
    if side <= min_side:
        # Base case: test the centre of the tiny square
        mx, my = sx + side / 2, sy + side / 2
        if math.hypot(mx - cx, my - cy) <= r:
            return side * side
        return 0.0

    half = side / 2
    return (
        circle_square_area(cx, cy, r, sx, sy, half, min_side)
        + circle_square_area(cx, cy, r, sx + half, sy, half, min_side)
        + circle_square_area(cx, cy, r, sx, sy + half, half, min_side)
        + circle_square_area(cx, cy, r, sx + half, sy + half, half, min_side)
    )


# --------------------------------------------------------------------------- #
#  Demo
# --------------------------------------------------------------------------- #

if __name__ == "__main__":
    # Unit circle centred at origin, square from (-1,-1) to (1,1)
    area = circle_square_area(0, 0, 1, -1, -1, 2, min_side=0.005)
    exact = math.pi  # circle fits entirely inside the square
    print(f"Approximate area: {area:.4f}")
    print(f"Exact area (pi) : {exact:.4f}")
    print(f"Error           : {abs(area - exact):.4f}")